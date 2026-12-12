"""Copies of takes at one loudness, for fair comparison by ear. Gain only: no limiting, no compression, originals untouched.
The level is the loudest one every file can reach with its true peak at or below -1 dBTP.
    python pipeline/level_match.py rhona=takes/<run>/P1-t01.wav mairi=takes/<run>/P1-t01.wav --label box-passage-matched
"""
import argparse, datetime, hashlib, json
from pathlib import Path
import numpy as np, pyloudnorm as pl, soundfile as sf
from scipy.signal import resample_poly
ROOT = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(); ap.add_argument("files", nargs="+", help="name=path"); ap.add_argument("--label", required=True); a = ap.parse_args()
db = lambda v: 20 * np.log10(v)
peak = lambda x: db(np.abs(resample_poly(x, 4, 1, axis=0)).max())
rows = []
for f in a.files:
    name, p = f.split("=", 1); x, sr = sf.read(ROOT / p)
    rows.append((name, p, x, sr, pl.Meter(sr).integrated_loudness(x), peak(x)))
target = min(l - 1 - t for *_, l, t in rows)
out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(parents=True, exist_ok=False); man = []
for n, (name, p, x, sr, l, t) in enumerate(rows, 1):
    y = x * 10 ** ((target - l) / 20); q = out / f"{n}-{name}.wav"; sf.write(q, y, sr, subtype="PCM_24")
    z, _ = sf.read(q)   # measured from the written file
    man.append({"file": q.name, "source": p, "source_sha256": hashlib.sha256((ROOT / p).read_bytes()).hexdigest(), "gain_db": round(target - l, 2), "lufs_before": round(l, 2), "lufs_after": round(pl.Meter(sr).integrated_loudness(z), 2), "true_peak_after_dbtp": round(float(peak(z)), 2), "length_s": round(len(z) / sr, 2)}); print(man[-1]["file"], {k: v for k, v in man[-1].items() if k not in ("file", "source", "source_sha256")})
(out / "manifest.json").write_text(json.dumps({"run": out.name, "tool": "pipeline/level_match.py", "target_lufs": round(target, 2), "files": man}, indent=2) + "\n", encoding="utf-8")
