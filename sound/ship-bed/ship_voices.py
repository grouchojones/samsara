"""More of the ship's own sounds, asked for 2026-12-27 ("the occasional clang. a hiss. a thrum rising and fading"). Each returns stereo audio at peak 1; the caller sets level and place.
hiss: air let go through a valve, two or three seconds. thrum: a deep engine note that climbs out of the hum and sinks back. clang: struck hull metal, a different piece for each seed.
"""
import numpy as np
from scipy.signal import butter, fftconvolve, sosfilt
SR = 44100; rms = lambda x: float(np.sqrt((x ** 2).mean()))
f_ = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=SR, output="sos"), x, axis=0)
_r = np.random.default_rng(27); _m = int(4 * SR); ROOM = f_(_r.standard_normal((_m, 2)) * np.exp(-np.arange(_m) / SR * 1.8)[:, None], 2600, "low"); ROOM /= np.sqrt((ROOM ** 2).sum(0))


def place(x, dry, pan=0.):   # dry: how near it is; pan -1..1
    w = np.stack([fftconvolve(x, ROOM[:, c]) for c in (0, 1)], 1); w[:len(x)] += dry * x[:, None] * rms(w) / max(rms(x), 1e-9); w = w * np.array([1 - .5 * max(pan, 0), 1 + .5 * min(pan, 0)]); return w / np.abs(w).max()


def hiss(length=2.6, seed=1, pan=0.):
    r = np.random.default_rng(seed); q = np.arange(int(length * SR)) / SR; x = f_(f_(r.standard_normal(len(q)), 1100, "high"), 5200, "low")
    return place(x * np.clip(q / .09, 0, 1) * np.exp(-q * 1.5) * np.clip((length - q) / .5, 0, 1), .5, pan)


def thrum(length=9., f=49., seed=1, pan=0.):   # beats faster as it climbs, slower as it sinks
    q = np.arange(int(length * SR)) / SR; a = np.sin(np.pi * q / length) ** 2; ph = 2 * np.pi * np.cumsum(f * (1 + .06 * a)) / SR; beat = 1 - .55 * (.5 + .5 * np.cos(2 * np.pi * np.cumsum(2.2 + 3.2 * a) / SR))
    return place(sum(g * np.sin(h * ph + h) for h, g in ((1, 1), (2, .9), (3, .6), (4, .4), (6, .2))) * a * beat, 1.2, pan)


def clang(f0=233., seed=5, pan=0., hard=.6):
    r = np.random.default_rng(seed); q = np.arange(int(3 * SR)) / SR; k = int(.004 * SR)
    x = sum(g * np.exp(-q * d) * np.sin(2 * np.pi * f0 * h * (1 + r.uniform(-.02, .02)) * q + r.uniform(0, 6.28)) for h, g, d in ((1, 1, 2.2), (1.52, .7, 2.8), (2.31, .55, 3.6), (3.17, .4, 5), (4.43, .25, 7), (5.9, .15, 10))); x[:k] += r.standard_normal(k) * np.linspace(1, 0, k) * hard; return place(x, .15, pan)
