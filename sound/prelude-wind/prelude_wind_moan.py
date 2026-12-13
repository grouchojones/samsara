"""Prelude wind, third pass - Skaligo bight. Amphetamine's moaning wind (pipeline/wind.py), played to Box's take.
The sea is almost gone. Timings and stillness are the v2 cue sheet's. M = N (narration time) + PRE.
Usage: python prelude_wind_moan.py NARRATION.wav OUTDIR [--pitch 1.0]
Writes wind-stem.wav and voice-stem.wav (24-bit, generator level)."""
import argparse, json, sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path[:0] = [str(Path(__file__).resolve().parents[2] / "pipeline"), str(Path(__file__).resolve().parent)]
from prelude_wind_v2_smooth import SR, PRE, POST, env, slow, filt, steady_bands, swell_curve, voice_gate
from wind import moan

WIND_DB, DUCK, SURF_DB, SEED = -40.0, 5.0, -16.0, 2009   # 2009 = 1998 + 11, Amphetamine's own wind seed


# Where each line starts in the locked take (the cue sheet's N times), and where the last one ends.
LINES = [1.16, 10.56, 12.74, 17.09, 21.60, 29.33, 36.23, 42.50, 47.59, 50.30, 55.72, 62.88, 65.90, 67.99]


def build(narr, pitch=1.0, lines=LINES, after=()):
    """`lines`: the same 14 times measured in another reading; every cue moves with its line.
    `after`: extra (narration time, gust) keys after the reading ends, e.g. wind in the pause before the title. Empty = the approved Prelude."""
    T = PRE + len(narr) / SR + POST; N = int(T * SR); t = np.arange(N) / SR
    M = lambda n: float(np.interp(n, [0] + LINES + [LINES[-1] + 10], [0] + list(lines) + [lines[-1] + 10])) + PRE
    gust = env([(0, 0), (2, .12), (7, 1), (10, .35), (12.3, .7), (M(2), .4), (M(9), .55), (M(16), .35), (M(23), .55), (M(30), .35),
                (M(38), .52), (M(47), .38), (M(49.4), .42), (M(51.5), .95), (M(55.5), .8), (M(56.5), .65), (M(58.2), 0),
                (M(68.1), 0)] + [(PRE + a, g) for a, g in after] + [(T - 3, .65), (T, 0)], t)
    gust = np.clip(gust * (1 + .15 * slow(N, .25, 1)), 0, 1)
    w = moan(gust, SR, WIND_DB, SEED, pitch)
    rng = np.random.default_rng(5); rng.standard_normal((N, 2))                  # the same surf noise as v2
    surf = filt(filt(np.cumsum(rng.standard_normal((N, 2)), 0), 'high', 25), 'low', 420); surf /= np.abs(surf).max()
    ends = env([(0, 0), (4, 1), (T - 3, 1), (T, 0)], t)
    surf = steady_bands(surf, (55, 120)) * ((.035 + .03 * swell_curve(t)) * ends)[:, None] * 10 ** (SURF_DB / 20)
    g = voice_gate(narr, N)
    L = dict(wind=w * (10 ** (-DUCK * g / 20))[:, None], surf=surf)
    voice = np.zeros(N); i0 = int(PRE * SR); voice[i0:i0 + len(narr)] = narr
    return sum(L.values()), voice, dict(L, gust=gust, gate=g)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("narration"); ap.add_argument("out"); ap.add_argument("--pitch", type=float, default=1.0); ap.add_argument("--lines", help="JSON list of 14 line times for a reading other than the locked take"); a = ap.parse_args()
    x, sr = sf.read(a.narration); assert sr == SR, sr
    bed, voice, _ = build(x if x.ndim == 1 else x.mean(1), a.pitch, json.loads(a.lines) if a.lines else LINES)
    sf.write(f"{a.out}/wind-stem.wav", bed, SR, subtype="PCM_24")
    sf.write(f"{a.out}/voice-stem.wav", np.stack([voice, voice], 1), SR, subtype="PCM_24")
    print("duration", round(len(bed) / SR, 2))
