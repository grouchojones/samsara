"""Change a word or two inside a finished synthetic take with Fish's audio infill (drama-3) and keep the rest of the performance.
    python pipeline/infill.py takes/<run>/x.wav --start 4.1 --end 4.4 --transcript "the whole new line" --label x --takes 6
Only for takes made by generate_ref.py from our own designed voices; no real person's voice, and none of Box's, may be sent."""
import argparse, datetime, hashlib, json, sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import requests
from generate import API, ROOT, api_key
from voices import redact
ap = argparse.ArgumentParser(); ap.add_argument("take", type=Path)
ap.add_argument("--start", type=float, required=True); ap.add_argument("--end", type=float, required=True)
ap.add_argument("--transcript", required=True); ap.add_argument("--label", required=True); ap.add_argument("--takes", type=int, default=4); a = ap.parse_args()
def designed(p):
    d = json.loads((p.parent / "manifest.json").read_text(encoding="utf-8"))
    return d.get("tool") == "pipeline/design.py" or (d.get("tool") == "pipeline/generate_ref.py" and all(designed(ROOT / r["file"]) for r in d["references"]))
src = (ROOT / a.take).resolve()
if not designed(src): sys.exit("refused: not a take of one of our own designed voices")
audio = src.read_bytes(); key = api_key(); out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(exist_ok=False)
f = {"transcript": a.transcript, "prefix_seconds": str(a.start), "suffix_seconds": str(a.end), "format": "wav"}
man = {"run": out.name, "tool": "pipeline/infill.py", "endpoint": f"POST {API}/v1/audio/infill", "model": "drama-3", "source": {"file": src.relative_to(ROOT).as_posix(), "sha256": hashlib.sha256(audio).hexdigest()}, "request": f, "takes": []}
def one(n):
    r = requests.post(f"{API}/v1/audio/infill", data=f, files={"audio": ("take.wav", audio, "audio/wav")}, timeout=180, headers={"Authorization": f"Bearer {key}", "model": "drama-3", "User-Agent": "python-client"})
    if not r.ok: return {"take": n, "error": [r.status_code, redact(r.text)[:300]]}
    p = out / f"I-t{n:02d}.wav"; p.write_bytes(r.content); return {"take": n, "file": p.name, "sha256": hashlib.sha256(r.content).hexdigest()}
with ThreadPoolExecutor(2) as pool:
    for t in pool.map(one, range(1, a.takes + 1)): man["takes"].append(t); print(out.name, t.get("file") or t["error"])
(out / "manifest.json").write_text(json.dumps(man, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
if any("error" in t for t in man["takes"]): sys.exit(1)
