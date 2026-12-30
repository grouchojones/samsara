"""Make a deeper version of an allowed synthetic clip, to use as a generate_ref.py reference. Part of the drop is by tape speed (the whole voice gets larger), the rest by pitch alone; length is kept.
    python pipeline/lower_clip.py takes/<design run>/x.wav --tape 1.5 --pitch 2 --label kat-lower-a        (semitones)
"""
import argparse, datetime, hashlib, json, subprocess, sys
from pathlib import Path
from generate import ROOT
ap = argparse.ArgumentParser(); ap.add_argument("clip", type=Path); ap.add_argument("--tape", type=float, required=True); ap.add_argument("--pitch", type=float, required=True); ap.add_argument("--label", required=True); ap.add_argument("--tempo", type=float, default=1.0, help="0.94 = 6 percent slower"); a = ap.parse_args()
src = (ROOT / a.clip).resolve(); m = json.loads((src.parent / "manifest.json").read_text(encoding="utf-8"))
from generate_ref import DESIGNED
if m.get("tool") != "pipeline/design.py" and not (m.get("tool") == "pipeline/generate.py" and m["takes"] and all(t.get("voice_id") in DESIGNED for t in m["takes"])): sys.exit("refused: only clips from a voice-design run, or takes in a designed voice")
out = ROOT / "takes" / f"{datetime.date.today():%Y-%m-%d}-{a.label}"; out.mkdir(); f = 2 ** (-a.tape / 12); g = 2 ** (-a.pitch / 12); p = out / src.name
subprocess.run(["ffmpeg", "-v", "error", "-i", str(src), "-af", f"aresample=44100,asetrate={round(44100 * f)},aresample=44100,rubberband=tempo={a.tempo / f:.6f}:pitch={g:.6f}:formant=preserved:pitchq=quality", "-c:a", "pcm_s16le", str(p)], check=True)
sha = lambda x: hashlib.sha256(x.read_bytes()).hexdigest()
(out / "manifest.json").write_text(json.dumps({"run": out.name, "tool": "pipeline/lower_clip.py", "source": {"file": src.relative_to(ROOT).as_posix(), "sha256": sha(src)}, "tape_semitones": -a.tape, "tempo": a.tempo, "pitch_semitones": -a.pitch, "file": p.name, "sha256": sha(p)}, indent=1) + "\n", encoding="utf-8"); print(p)
