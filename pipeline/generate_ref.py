"""Fish takes in a voice given as a reference clip in the request (zero-shot). No voice model is made and none is stored.

    python pipeline/generate_ref.py N2G --units <file> --respell direction/respell.json --ref takes/<run>/x.wav --ref-text "..." --label x --takes 3 --speed 1.12

Same units, text checks and settings as generate.py. The clip and its exact transcript go with each request as MessagePack.
Only clips from a box-eleven run, or from a Fish voice-design run (synthetic, from our own written briefs), are accepted: no real person's audio, and never Ashleigh's.
"""
import argparse, datetime, hashlib, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import msgpack, requests
from generate import API, MODEL, ROOT, USD_PER_MB, api_key, prepare
from voices import redact


DESIGNED = {"<fish-voice:kat-a>", "<fish-voice:kat-hailey>", "<fish-voice:waldo-mason>", "<fish-voice:waldo-cody>", "<fish-voice:waldo-liam>", "<fish-voice:atomic-oliver>", "<fish-voice:atomic-rupert>", "<fish-voice:ke2-tuva>"}   # voices designed from written briefs, ours or Fish's own (source: voice_design); never Box, never a real person


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("unit", nargs="+")
    for k in ("units", "respell"): ap.add_argument("--" + k, type=Path, required=True)
    ap.add_argument("--ref", type=Path, nargs="+", required=True, help="one clip, or several of the same words")
    ap.add_argument("--ref-text", nargs="+", required=True, help="one text for every clip, or one a clip"); ap.add_argument("--label", required=True)
    ap.add_argument("--takes", type=int, default=1); ap.add_argument("--speed", type=float, default=1.0)
    a = ap.parse_args()
    refs = [(ROOT / x).resolve() for x in a.ref]; texts = a.ref_text * len(refs) if len(a.ref_text) == 1 else a.ref_text
    if len(texts) != len(refs): sys.exit("give one --ref-text, or one for each clip")
    def allowed(x):
        run = ROOT / "takes" / x.relative_to(ROOT / "takes").parts[0]; m = run / "manifest.json"
        if "box-eleven" in run.name: return True
        d = json.loads(m.read_text(encoding="utf-8")) if m.exists() else {}
        if d.get("tool") == "pipeline/generate.py" and d.get("takes") and all(t.get("voice_id") in DESIGNED for t in d["takes"]): return True   # a take in one of our own designed voices
        if d.get("tool") == "pipeline/lower_clip.py": return allowed(ROOT / d["source"]["file"])   # a deeper copy of an allowed clip
        return d.get("tool") == "pipeline/design.py" or (d.get("tool") == "pipeline/generate_ref.py" and all(allowed(ROOT / r["file"]) for r in d["references"]))   # a take made from an allowed clip
    if not all(map(allowed, refs)): sys.exit("refused: the reference must come from a box-eleven run or a voice-design run")
    read = lambda p: json.loads((ROOT / p).read_text(encoding="utf-8")); units, table = read(a.units), read(a.respell)
    jobs = [prepare(u, units[u], table) for u in a.unit]; clips = [x.read_bytes() for x in refs]; key = api_key()
    out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(exist_ok=False)
    man = {"run": out.name, "tool": "pipeline/generate_ref.py", "endpoint": f"POST {API}/v1/tts", "units": a.units.as_posix(),
           "references": [{"file": x.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(c).hexdigest(), "text": t} for x, c, t in zip(refs, clips, texts)], "takes": []}

    def one(job):
        j, n = job; body = {"text": j["sent"], "temperature": 0.7, "top_p": 0.7, "repetition_penalty": 1.2, "max_new_tokens": 4096,
            "chunk_length": 300, "normalize": True, "latency": "normal", "format": "wav", "sample_rate": 44100,
            "prosody": {"speed": a.speed, "volume": 0, "normalize_loudness": False}}
        t = {"take": n, **{k: v for k, v in j.items() if k != "sent"}, "model": MODEL, "request_body": body}
        r = requests.post(f"{API}/v1/tts", data=msgpack.packb({**body, "references": [{"audio": c, "text": t} for c, t in zip(clips, texts)]}), timeout=300,
                          headers={"Authorization": f"Bearer {key}", "Content-Type": "application/msgpack", "model": MODEL, "User-Agent": "python-client"})
        if not r.ok: return {**t, "error": [r.status_code, redact(r.text)[:400]]}
        p = out / f"{j['unit']}-t{n:02d}.wav"; p.write_bytes(r.content); b = len(j["sent"].encode())
        return {**t, "file": p.name, "sha256": hashlib.sha256(r.content).hexdigest(), "input_bytes": b, "cost_usd_estimated": round(b * USD_PER_MB / 1e6, 5)}

    with ThreadPoolExecutor(2) as pool:
        for t in pool.map(one, [(j, n) for j in jobs for n in range(1, a.takes + 1)]):
            man["takes"].append(t); print(out.name, t.get("file") or t["error"], t.get("cost_usd_estimated"))
            (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if any("error" in t for t in man["takes"]): sys.exit(1)


if __name__ == "__main__": main()
