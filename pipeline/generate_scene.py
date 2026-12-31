"""Two or more of our own designed voices playing a scene in one Fish take, so they answer each other.
    python pipeline/generate_scene.py scenes.json SCENE --label x --takes 3
scenes.json: {SCENE: {"speakers": {"Name": [{"file": clip, "text": its words}, ...]}, "turns": [["Name", "[direction] words"], ...]}}
The clips go with the request; no voice is stored. The same rule on clips as generate_ref.py: designed voices only, no real person's audio.
"""
import argparse, datetime, hashlib, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import msgpack, requests
from generate import API, MODEL, ROOT, USD_PER_MB, api_key
from generate_ref import DESIGNED
from voices import redact


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("scenes", type=Path); ap.add_argument("scene"); ap.add_argument("--label", required=True); ap.add_argument("--takes", type=int, default=1); ap.add_argument("--speed", type=float, default=1.0, help="Fish's own speed control; 1.3 for repartee"); a = ap.parse_args()
    def allowed(x):
        run = ROOT / "takes" / x.relative_to(ROOT / "takes").parts[0]; m = run / "manifest.json"
        if "box-eleven" in run.name: return True
        d = json.loads(m.read_text(encoding="utf-8")) if m.exists() else {}
        if d.get("tool") == "pipeline/generate.py" and d.get("takes") and all(t.get("voice_id") in DESIGNED for t in d["takes"]): return True   # a take in one of our own designed voices
        if d.get("tool") == "pipeline/lower_clip.py": return allowed(ROOT / d["source"]["file"])   # a deeper copy of an allowed clip
        return d.get("tool") == "pipeline/design.py" or (d.get("tool") == "pipeline/generate_ref.py" and all(allowed(ROOT / r["file"]) for r in d["references"]))   # a take made from an allowed clip
    sc = json.loads(a.scenes.read_text(encoding="utf-8"))[a.scene]; names = list(sc["speakers"]); refs = []; rec = {}
    for n in names:
        fs = [(ROOT / c["file"]).resolve() for c in sc["speakers"][n]]
        if not all(map(allowed, fs)): sys.exit("refused: designed voices only")
        refs.append([{"audio": f.read_bytes(), "text": c["text"]} for f, c in zip(fs, sc["speakers"][n])]); rec[n] = [{**c, "sha256": hashlib.sha256(f.read_bytes()).hexdigest()} for f, c in zip(fs, sc["speakers"][n])]
    text = "".join(f"<|speaker:{names.index(n)}|>{t}" for n, t in sc["turns"]); key = api_key(); out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(exist_ok=False)
    body = {"text": text, "temperature": 0.7, "top_p": 0.7, "repetition_penalty": 1.2, "max_new_tokens": 4096, "chunk_length": 300, "normalize": True, "latency": "normal", "format": "wav", "sample_rate": 44100, "prosody": {"speed": a.speed, "volume": 0, "normalize_loudness": False}}
    man = {"run": out.name, "tool": "pipeline/generate_scene.py", "scene": a.scene, "speakers": rec, "model": MODEL, "request_body": body, "takes": []}

    def one(n):
        r = requests.post(f"{API}/v1/tts", data=msgpack.packb({**body, "references": refs}), timeout=300, headers={"Authorization": f"Bearer {key}", "Content-Type": "application/msgpack", "model": MODEL, "User-Agent": "python-client"})
        if not r.ok: return {"take": n, "error": [r.status_code, redact(r.text)[:400]]}
        p = out / f"{a.scene}-t{n:02d}.wav"; p.write_bytes(r.content); return {"take": n, "file": p.name, "sha256": hashlib.sha256(r.content).hexdigest(), "cost_usd_estimated": round(len(text.encode()) * USD_PER_MB / 1e6, 5)}

    with ThreadPoolExecutor(2) as pool:
        for t in pool.map(one, range(1, a.takes + 1)): man["takes"].append(t); print(out.name, t.get("file") or t["error"])
    (out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    if any("error" in t for t in man["takes"]): sys.exit(1)


if __name__ == "__main__": main()
