"""Prelude bed, fourth pass: the approved moaning wind (prelude_wind_moan.py, unchanged) with the sea brought in,
and optionally one distant gull in the lull before Box's first line.

The director asked: "can we add the sounds of the sea? perhaps a lonesome gull cawing?" (2026-12-13).
Sound bible v0.3, Prelude: bed "wind off the Freezer, a cold sea with pack ice, sand"; leave out "birds".
Approved without the gull: "1-sea-with-box.wav is stunning. we don't need the gull." (2026-12-13).
The gull option is kept only as a record of what was tried; it is off unless --gull is given.

Sea = the moan pass's low swell, raised SEA_UP dB, plus a wash of breaking water that follows each swell's crest.
Both dip DUCK_SEA dB under Box. The wind still leads.

Usage: python prelude_wind_sea.py NARRATION.wav OUTDIR --lines JSON [--gull SOURCE.wav --gull-span 6.15 7.75]
Writes bed-stem.wav (wind + sea [+ gull]) and voice-stem.wav (24-bit, generator level)."""
import argparse, json, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import fftconvolve
sys.path[:0] = [str(Path(__file__).resolve().parents[2] / "pipeline"), str(Path(__file__).resolve().parent)]
from prelude_wind_v2_smooth import SR, PRE, env, filt, steady_bands, swell_curve, voice_gate
import prelude_wind_moan as moan

SEA_UP, WASH_DB, DUCK_SEA = 8.0, -4.0, 3.0      # swell +8 dB; wash 4 dB under the raised swell; both dip 3 dB under Box
GULL_AT, GULL_DB, GULL_PAN = 10.0, -4.0, -0.35  # in the lull after the opening gust, 4 s before Box; 4 dB under the wind there; a little left
rms = lambda x: float(np.sqrt(np.mean(np.square(x)) + 1e-20))


def wash(t, n):
    """Breaking water: mid-band noise that swells just after each crest of the low swell and drains away."""
    rng = np.random.default_rng(11)
    x = filt(filt(rng.standard_normal((n, 2)), 'high', 300), 'low', 2500)
    x = steady_bands(x, (600, 1200))
    s = swell_curve(np.maximum(t - 0.8, 0))                        # the break comes 0.8 s after the swell
    return x * (s ** 1.5)[:, None]


def distant(call, seed=7):
    """A call heard far off over water: thin at both ends, a soft tail, nothing close."""
    call = call.copy(); f = int(0.08 * SR); call[:f] *= np.linspace(0, 1, f); call[-f:] *= np.linspace(1, 0, f)
    y = filt(filt(call, 'high', 650), 'low', 4200)
    r = np.random.default_rng(seed); k = int(1.4 * SR); tt = np.arange(k) / SR
    ir = r.standard_normal(k) * np.exp(-tt / 0.35); ir = filt(ir, 'low', 3000); ir /= np.sqrt(np.sum(ir ** 2))
    wet = fftconvolve(y, ir); wet = np.pad(wet, (0, len(y) + k - len(wet)))
    dry = np.concatenate([y, np.zeros(k)])
    return 0.55 * dry + 0.8 * wet


def build(narr, lines, gull=None, after=()):
    bed, voice, L = moan.build(narr, 1.0, lines, after)
    n = len(bed); t = np.arange(n) / SR; g = L["gate"]; duck = (10 ** (-DUCK_SEA * g / 20))[:, None]
    ends = env([(0, 0), (4, 1), (t[-1] - 3, 1), (t[-1], 0)], t)[:, None]
    swell = L["surf"] * 10 ** (SEA_UP / 20)
    w = wash(t, n); w *= rms(swell) / rms(w) * 10 ** (WASH_DB / 20)
    layers = dict(wind=L["wind"], swell=swell * duck, wash=w * ends * duck)
    if gull is not None:
        c = distant(gull)
        a = int(GULL_AT * SR); lull = layers["wind"][a: a + int(2 * SR)]
        c *= rms(lull) / rms(c[np.abs(c) > np.abs(c).max() * 0.1]) * 10 ** (GULL_DB / 20)
        p = np.array([np.sqrt((1 - GULL_PAN) / 2), np.sqrt((1 + GULL_PAN) / 2)])
        gl = np.zeros((n, 2)); gl[a: a + len(c)] = c[: n - a, None] * p
        layers["gull"] = gl
    return sum(layers.values()), voice, layers


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("narration"); ap.add_argument("out")
    ap.add_argument("--lines", required=True, help="JSON list of the reading's 14 line times (as for prelude_wind_moan.py)")
    ap.add_argument("--gull"); ap.add_argument("--gull-span", type=float, nargs=2, default=[6.15, 7.75]); a = ap.parse_args()
    x, sr = sf.read(a.narration); assert sr == SR, sr
    gull = None
    if a.gull:
        y, gsr = sf.read(a.gull); assert gsr == SR, gsr
        y = y if y.ndim == 1 else y.mean(1); gull = y[int(a.gull_span[0] * SR): int(a.gull_span[1] * SR)]
    bed, voice, _ = build(x if x.ndim == 1 else x.mean(1), json.loads(a.lines), gull)
    sf.write(f"{a.out}/bed-stem.wav", bed, SR, subtype="PCM_24")
    sf.write(f"{a.out}/voice-stem.wav", np.stack([voice, voice], 1), SR, subtype="PCM_24")
    print("duration", round(len(bed) / SR, 2))
