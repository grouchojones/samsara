"""Blind listening reels from a design run: one reel a brief (or one for the whole run with --pool), clips shuffled, all at one loudness. Gain only; originals untouched.
Each reel has 1 s of silence first and a gap between clips. The numbered list has start times only; which clip is which is in the manifest's "key".
The level is the loudest one that every clip in every reel can reach with its true peak at or below -1 dBTP.
    python pipeline/reel.py takes/<design run> --label box-design-c-reels --seed 1 [--pool psych] [--skip HA-p-1 ...]
"""
import argparse, datetime, hashlib, json, random, sys
from pathlib import Path
import numpy as np, pyloudnorm as pl, soundfile as sf
from scipy.signal import resample_poly
ROOT = Path(__file__).resolve().parent.parent
ap = argparse.ArgumentParser(); ap.add_argument("run", type=Path); ap.add_argument("--label", required=True); ap.add_argument("--seed", type=int, required=True)
ap.add_argument("--gap", type=float, default=2.0); ap.add_argument("--lead", type=float, default=1.0); ap.add_argument("--skip", nargs="*", default=[]); ap.add_argument("--pool", help="one reel of every clip, with this name"); ap.add_argument("--target", type=float, help="LUFS, to match another reel; no louder than the clips allow"); a = ap.parse_args()
src = json.loads((a.run / "manifest.json").read_text(encoding="utf-8")); names = {c["name"] for c in src["candidates"]}
if set(a.skip) - names: sys.exit(f"not in the run: {sorted(set(a.skip) - names)}")
peak = lambda x: 20 * np.log10(np.abs(resample_poly(x, 4, 1)).max())
reels = {}
for c in src["candidates"]:
    if c["name"] in a.skip: continue
    raw = (a.run / c["file"]).read_bytes()
    if hashlib.sha256(raw).hexdigest() != c["sha256"]: sys.exit(f"{c['file']} does not match its manifest")
    x, sr = sf.read(a.run / c["file"])
    if x.ndim > 1 or sr != 44100: sys.exit(f"{c['file']}: expected 44.1 kHz mono")
    reels.setdefault(a.pool or c["name"].split("-")[0], []).append((c, x, pl.Meter(sr).integrated_loudness(x), peak(x)))
target = min(l - 1 - t for r in reels.values() for *_, l, t in r)
if a.target is not None:
    if a.target > target: sys.exit(f"the loudest level these clips can all reach is {target:.2f} LUFS")
    target = a.target
rng = random.Random(a.seed)
out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(parents=True, exist_ok=False); man = []
for brief, clips in reels.items():
    rng.shuffle(clips); parts = [np.zeros(round(a.lead * sr))]; at = len(parts[0]); key = []
    for n, (c, x, l, t) in enumerate(clips, 1):
        key.append({"number": n, "start_s": round(at / sr, 2), "candidate": c["name"], "sha256": c["sha256"], "gain_db": round(target - l, 2), "lufs_before": round(l, 2)})
        gap = np.zeros(round(a.gap * sr) if n < len(clips) else sr); parts += [x * 10 ** ((target - l) / 20), gap]; at += len(x) + len(gap)
    y = np.concatenate(parts); f = out / f"{brief}-reel.wav"; sf.write(f, y, sr, subtype="PCM_24")
    (out / f"{brief}-list.txt").write_text("".join(f"{k['number']}  {int(k['start_s'] // 60)}:{k['start_s'] % 60:04.1f}\n" for k in key), encoding="utf-8")
    man.append({"file": f.name, "sha256": hashlib.sha256(f.read_bytes()).hexdigest(), "length_s": round(len(y) / sr, 2), "true_peak_dbtp": round(float(peak(y)), 2), "key": key}); print(f.name, man[-1]["length_s"], man[-1]["true_peak_dbtp"])
(out / "manifest.json").write_text(json.dumps({"run": out.name, "tool": "pipeline/reel.py", "source_run": src["run"], "shuffle_seed": a.seed, "lead_s": a.lead, "gap_s": a.gap, "target_lufs": round(target, 2), "skipped": a.skip, "reels": man}, indent=2) + "\n", encoding="utf-8")
