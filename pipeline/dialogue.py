"""Generate a passage in multi-speaker mode, so each line is performed off the one before it. Ported from Amphetamine.
    python pipeline/dialogue.py script/auditions/ch1-exchange.json X --cast P=psych-a K=kat-a --script script/<text>.md --label ch1-exchange --takes 3
Passages: {unit: [[speaker, "[direction] line"], ...]}. Every line is checked against --script before anything is paid for.
Voice names come from casting/voices.local.json and are turned into ids only when sending. Takes run three at once.
"""
import argparse, datetime, hashlib, json, re, sys, urllib.error
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from generate import API, MODEL, ROOT, USD_PER_MB, api_key, call
from voices import redact, token


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("passages", type=Path); ap.add_argument("unit")
    ap.add_argument("--cast", nargs="+", required=True); ap.add_argument("--label", required=True)
    ap.add_argument("--script", type=Path, required=True); ap.add_argument("--takes", type=int, default=3); a = ap.parse_args()
    norm = lambda s: " ".join(re.sub(r"[^a-z0-9']+", " ", s.replace("’", "'").lower()).split())
    script = f" {norm((ROOT / a.script).read_text(encoding='utf-8'))} "; turns = json.loads((ROOT / a.passages).read_text(encoding="utf-8"))[a.unit]
    for _, t in turns:
        if f" {norm(re.sub(r'\[[^\]]*\]|</?[a-z]+>', ' ', t))} " not in script: sys.exit(f"not in script: {t!r}")
    cast = {k: token(v) for k, v in (c.split("=") for c in a.cast)}; order = list(cast)
    sent = "".join(f"<|speaker:{order.index(w)}|>{t}" for w, t in turns)
    body = {"text": sent, "reference_id": [cast[k] for k in order], "temperature": 0.7, "top_p": 0.7, "repetition_penalty": 1.2, "max_new_tokens": 4096,
            "chunk_length": 300, "condition_on_previous_chunks": True, "normalize": True, "latency": "normal", "format": "wav", "sample_rate": 44100,
            "prosody": {"speed": 1.0, "volume": 0, "normalize_loudness": False}}
    key = api_key(); out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(exist_ok=False); size = len(sent.encode())
    man = {"run": out.name, "tool": "pipeline/dialogue.py", "endpoint": f"POST {API}/v1/tts", "passages": a.passages.as_posix(), "unit": a.unit, "turns": turns,
           "cast": cast, "model": MODEL, "request_body": body, "note": "No seed: rerunning reproduces the request, not the samples.", "takes": []}

    def one(n):
        try: audio = call("POST", "/v1/tts", key, body, {"model": MODEL})
        except urllib.error.HTTPError as e: return {"take": n, "error": [e.code, redact(e.read().decode("utf-8", "replace"))[:400]]}
        p = out / f"{a.unit}-t{n:02d}.wav"; p.write_bytes(audio)
        return {"take": n, "file": p.name, "sha256": hashlib.sha256(audio).hexdigest(), "input_bytes": size, "cost_usd_estimated": round(size * USD_PER_MB / 1e6, 5)}

    with ThreadPoolExecutor(3) as pool:
        for t in pool.map(one, range(1, a.takes + 1)):
            man["takes"].append(t); print(out.name, t.get("file") or t["error"], t.get("cost_usd_estimated"))
            (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if any("error" in t for t in man["takes"]): sys.exit(1)


if __name__ == "__main__": main()
