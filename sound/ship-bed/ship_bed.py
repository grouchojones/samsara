"""The quiet ship bed: the Seed King at night, for any length. Approved by Groucho 2026-12-27 ("the quiet ship is perfect"; "that's our sound. our silence.").
Hum throughout; far-off voices, clangs and a machine spinning up where the caller puts them. No boom, no wind.
Same sounds, seeds and balance as takes/2026-12-27-ch1-quiet-ship-listen-b, made for voices at VOICE_LUFS: scale both together.

    hum, fx = bed(seconds, [("voices", at_s), ("voices2", at_s), ("clang", at_s), ("clang low", at_s), ("machine", at_s)], takes_folder)
"""
import numpy as np, soundfile as sf
from scipy.signal import butter, fftconvolve, sosfilt
SR = 44100; VOICE_LUFS = -24.5; db = lambda q: 10 ** (q / 20); rms = lambda x: float(np.sqrt((x ** 2).mean()))
lp = lambda x, f, o=2: sosfilt(butter(o, f, fs=SR, output="sos"), x, axis=0); hp = lambda x, f, o=2: sosfilt(butter(o, f, "high", fs=SR, output="sos"), x, axis=0)
B, K = "2026-12-27-ch1-psych-design-b/", "2026-12-27-ch1-kat-design-b/"
# name: (peak dBFS, pan); the levels include the 3 dB rise asked for
LEVEL = {"voices": (-30, (.7, 1)), "voices2": (-32, (1, .75)), "clang": (-29, (1, .6)), "clang low": (-31, (.6, 1)), "machine": (-29, (.75, 1))}


def bed(seconds, events, takes):
    n = int(seconds * SR); t = np.arange(n) / SR; rng = np.random.default_rng(27)
    m = int(4.5 * SR); far = lp(rng.standard_normal((m, 2)) * np.exp(-np.arange(m) / SR * 1.7)[:, None], 1500); a = int(.03 * SR)
    far[:a] *= np.linspace(0, 1, a)[:, None]; far /= np.sqrt((far ** 2).sum(0))

    def away(x):   # nearly all reverberation: a long way off, down a corridor
        w = np.stack([fftconvolve(x, far[:, c]) for c in (0, 1)], 1); w[:len(x)] += .12 * x[:, None] * rms(w) / max(rms(x), 1e-9); return w

    def clang(f0, seed):
        r = np.random.default_rng(seed); q = np.arange(3 * SR) / SR; k = int(.004 * SR)
        x = sum(g * np.exp(-q * d) * np.sin(2 * np.pi * f0 * h * q + r.uniform(0, 6.28)) for h, g, d in ((1, 1, 2.2), (1.52, .7, 2.8), (2.31, .55, 3.6), (3.17, .4, 5), (4.43, .25, 7), (5.9, .15, 10)))
        x[:k] += r.standard_normal(k) * np.linspace(1, 0, k) * .8; return away(x)

    def murmur(clips, length):   # unused design clips, overlapped until no word survives
        b = np.zeros(int(length * SR)); k = int(.5 * SR)
        for p, at in clips:
            y = sf.read(takes / p)[0]; h = int(.005 * SR); e = np.array([np.sqrt((y[i:i + h] ** 2).mean()) for i in range(0, len(y) - h, h)]); i = np.flatnonzero(e > .012 * e.max())
            y = y[max(0, i[0] * h - h * 4):(i[-1] + 9) * h]; y = y / np.sqrt(np.mean(np.sort(y ** 2)[len(y) // 2:])); s = int(at * SR); c = min(len(y), len(b) - s); b[s:s + c] += y[:c]
        b = lp(hp(b, 220, 4), 620, 4); b[:k] *= np.linspace(0, 1, k); b[-k:] *= np.linspace(1, 0, k); return away(b)

    def machine(length=5.5):   # a rotor climbing to speed, then falling away
        q = np.arange(int(length * SR)) / SR; ph = 2 * np.pi * np.cumsum(55 + 210 * (1 - np.exp(-q / 1.9))) / SR
        x = sum(g * np.sin(h * ph + .15 * np.sin(ph / 6)) for h, g in ((1, 1), (2, .5), (3, .3), (5, .12))); return away(lp(x * np.clip(q / 2.2, 0, 1) ** 1.5 * np.clip((length - q) / 1.8, 0, 1), 1100))

    hum = np.zeros((n, 2))
    for f, g in ((49, 1), (98, .7), (147, .28), (196, .2), (294, .12), (441, .05)):
        for c in (0, 1): hum[:, c] += g * np.sin(2 * np.pi * (f + (.11 if c else -.11) * f / 98) * t + rng.uniform(0, 6.28))
    air = lp(hp(rng.standard_normal((n, 2)), 180), 700); hum = (hum / rms(hum) + .35 * air / rms(air)) * (1 + .25 * np.sin(2 * np.pi * t / 11.3) * np.sin(2 * np.pi * t / 7.1 + 1))[:, None]; hum *= db(-46) / rms(hum)
    make = {"voices": lambda: murmur([(B + "PG-p-1.wav", 0), (K + "KF-q-1.wav", .7)], 3.6), "voices2": lambda: murmur([(K + "KE-q-1.wav", 0), (B + "PE-q-2.wav", .4)], 2.2),
            "clang": lambda: clang(233, 5), "clang low": lambda: clang(174, 9), "machine": machine}
    fx = np.zeros((n, 2))
    for name, at in events:
        x = make[name](); peak, pan = LEVEL[name]; x = x * db(peak) / np.abs(x).max() * np.array(pan); s = int(at * SR); c = min(len(x), n - s); fx[s:s + c] += x[:c]
    return hum, fx
