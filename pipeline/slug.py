"""The intro slug: the theme, then Box says the title over it. Built the way Amphetamine's Episode 1 credits were
(see docs/specs/intro-slug-v0.1.md, which has the numbers and where they came from).

    python pipeline/slug.py --voice takes/<run>/S1-t01.wav --label slug-mix-a

Makes one file per theme region (default: both, curtain and bed) in takes/<date>-<label>/, plus manifest.json.
Gain and fades only: no processing of the voice.

Timeline, in seconds from the music's first sample (the listening copy adds --lead of silence in front):
    0          the region starts, faded in on an S-curve (--fade-in, Amphetamine's 4.5 s esin)
    3.0-4.0    the music dips --duck-db (Amphetamine: 8 dB) for the voice
    3.5        Box: "Escape From Samsara. Book One of The Spiral Tribe. By Groucho Jones."
    end+0.3    the music rises back over --rise seconds (Amphetamine: 2 s)
    then       curtain: plays to its composed end, no added fade
               bed: a 10 s quarter-sine fade ending at source 0:31.3, the bed's natural breath (Amphetamine's rule)
"""
import argparse, datetime, hashlib, json
from pathlib import Path

import numpy as np
import pyloudnorm as pyln
import soundfile as sf
from scipy.signal import resample_poly

ROOT = Path(__file__).resolve().parent.parent
THEME = ROOT / "music" / "Gas Stop, Prom Night [2316851213].wav"
THEME_SHA = "8e743c6bcc4d94e215d92a1530a455e67901c245b3f2912b1283d366cf3ce2be"
# Source times in the theme file (Amphetamine specs/theme_music_spec.md). The bed is never heard past 31.3 s.
REGIONS = {"curtain": (280.0, None), "bed": (2.0, 31.3)}


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def stereo(x):
    return np.stack([x, x], 1) if x.ndim == 1 else x


def esin(n):   # S-curve, 0 -> 1
    return 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, n))


def qsin(n):   # quarter sine, 0 -> 1
    return np.sin(np.linspace(0, np.pi / 2, n))


def ramp(env, sr, t0, dur, a, b, shape):
    """Move the envelope from gain a to gain b between t0 and t0+dur, and hold b after."""
    i, n = int(round(t0 * sr)), max(1, int(round(dur * sr)))
    c = shape(n)
    seg = a + (b - a) * c
    env[i:i + n] = seg[:max(0, len(env) - i)]
    env[i + n:] = b
    return env


def true_peak_db(x, sr):
    up = resample_poly(x, 4, 1, axis=0)
    return 20 * np.log10(np.max(np.abs(up)) + 1e-12)


ap = argparse.ArgumentParser()
ap.add_argument("--voice", required=True, help="the chosen take of Box saying the slug")
ap.add_argument("--label", required=True)
ap.add_argument("--region", choices=["both", "curtain", "bed"], default="both")
ap.add_argument("--theme", type=Path, default=THEME)
ap.add_argument("--lead", type=float, default=1.0, help="silence before the music (director: listening copies start with a beat)")
ap.add_argument("--fade-in", type=float, default=4.5)
ap.add_argument("--voice-at", type=float, default=3.5)
ap.add_argument("--duck-db", type=float, default=-8.0)
ap.add_argument("--duck-at", type=float, default=3.0)
ap.add_argument("--duck-len", type=float, default=1.0)
ap.add_argument("--rise-after", type=float, default=0.3)
ap.add_argument("--rise", type=float, default=2.0)
ap.add_argument("--bed-fade", type=float, default=10.0)
ap.add_argument("--voice-lufs", type=float, default=-16.0, help="voice loudness before the mix gain")
ap.add_argument("--lufs", type=float, default=-16.0)
ap.add_argument("--tp", type=float, default=-1.0)
ap.add_argument("--out-dir", type=Path, help="testing only: write here instead of takes/")
ap.add_argument("--gate-db", type=float, default=-50.0, help="trim the take's leading and trailing silence below this")
a = ap.parse_args()

if not a.theme.exists():
    raise SystemExit(f"theme not found: {a.theme}")
theme_sha = sha(a.theme)
if a.theme == THEME and theme_sha != THEME_SHA:
    raise SystemExit("theme file differs from the one the region times were set on: check its duration and times first")

th, sr = sf.read(a.theme)
th = stereo(th)
v, vsr = sf.read(ROOT / a.voice if not Path(a.voice).is_absolute() else a.voice)
if vsr != sr:
    v = resample_poly(v, sr, vsr, axis=0)
v = stereo(v)

# Trim the take to its words (50 ms kept either side), then set its loudness.
lvl = 20 * np.log10(np.abs(v).max(1) + 1e-12)
on = np.where(lvl > a.gate_db)[0]
pad = int(0.05 * sr)
v = v[max(0, on[0] - pad):min(len(v), on[-1] + pad)]
meter = pyln.Meter(sr)
v_lufs_raw = meter.integrated_loudness(v)
v_gain_db = a.voice_lufs - v_lufs_raw
v = v * 10 ** (v_gain_db / 20)
v_len = len(v) / sr
v_end = a.voice_at + v_len

out = (a.out_dir or ROOT / "takes") / f"{datetime.date.today():%Y-%m-%d}-{a.label}"
out.mkdir(parents=True, exist_ok=False)   # never overwrite a run
manifest = {
    "run": out.name, "tool": "pipeline/slug.py", "tool_sha256": sha(__file__), "args": {k: str(x) for k, x in vars(a).items()},
    "spec": "docs/specs/intro-slug-v0.1.md",
    "theme": str(a.theme.relative_to(ROOT)) if a.theme.is_relative_to(ROOT) else str(a.theme), "theme_sha256": theme_sha,
    "voice": a.voice, "voice_sha256": sha(ROOT / a.voice if not Path(a.voice).is_absolute() else a.voice),
    "voice_trimmed_s": round(v_len, 3), "voice_gain_db": round(v_gain_db, 2),
    "files": {},
}

for name in (["curtain", "bed"] if a.region == "both" else [a.region]):
    s0, s1 = REGIONS[name]
    m = th[int(round(s0 * sr)):(None if s1 is None else int(round(s1 * sr)))].copy()
    n = len(m)
    env = np.ones(n)
    env = ramp(env, sr, 0, a.fade_in, 0.0, 1.0, esin)
    duck = 10 ** (a.duck_db / 20)
    # The dip rides on top of the fade-in: work it as a second envelope and multiply.
    dip = np.ones(n)
    dip = ramp(dip, sr, a.duck_at, a.duck_len, 1.0, duck, qsin)
    dip = ramp(dip, sr, v_end + a.rise_after, a.rise, duck, 1.0, qsin)
    env = env * dip
    if name == "bed":   # the bed fades out over its last phrases and ends at its breath
        fo = int(round(a.bed_fade * sr))
        env[-fo:] *= qsin(fo)[::-1]
    m = m * env[:, None]
    total = max(n, int(round(v_end * sr)) + 1)
    mix = np.zeros((total, 2))
    mix[:n] += m
    i = int(round(a.voice_at * sr))
    mix[i:i + len(v)] += v
    # One static gain for the whole slug: loudness target, unless the true peak says less.
    lufs0 = meter.integrated_loudness(mix)
    g = a.lufs - lufs0
    tp = true_peak_db(mix, sr) + g
    if tp > a.tp:
        g -= tp - a.tp
    mix = mix * 10 ** (g / 20)
    # Voice over music, measured while she speaks.
    vi, vj = i, i + len(v)
    over = meter.integrated_loudness(mix[vi:vj]) - meter.integrated_loudness(m[vi:vj] * 10 ** (g / 20)) if vj - vi > sr * 0.5 else None
    mix = np.concatenate([np.zeros((int(round(a.lead * sr)), 2)), mix])
    f = out / f"slug-{name}.wav"
    sf.write(f, mix, sr, subtype="PCM_16")
    tail = mix[-sr:]
    manifest["files"][f.name] = {
        "sha256": sha(f), "region_source_s": [s0, s1 if s1 is not None else round(len(th) / sr, 3)],
        "length_s": round(len(mix) / sr, 3), "voice_in_s": round(a.lead + a.voice_at, 3), "voice_out_s": round(a.lead + v_end, 3),
        "music_back_up_s": round(a.lead + v_end + a.rise_after + a.rise, 3),
        "mix_gain_db": round(g, 2), "lufs": round(meter.integrated_loudness(mix), 1), "true_peak_dbtp": round(true_peak_db(mix, sr), 1),
        "voice_over_music_lu": None if over is None else round(over, 1),
        "final_second_dbfs": round(20 * np.log10(np.abs(tail).max() + 1e-12), 1),
    }
    print(f.name, json.dumps(manifest["files"][f.name]))

(out / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
print(out / "manifest.json")
