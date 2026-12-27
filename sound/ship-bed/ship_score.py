"""The ship's soundtrack: a rumble and a hum that waver in and out under Box and swell in the spaces between her sentences. Proposed 2026-12-27 for Ch 1 Section A
("i want a soundtrack here. under box. a rumble, a hum, wavering in and out"; "portent"; "an existential crisis brewing"). Sits with ship_bed.py's hum, on the same low G,
which is also the bass note of the theme. No strikes, no boom, no wind.

    x = score(seconds, dread)      dread: function of time (array, s) -> 0..1, how much of the uneasy note has crept in
"""
import numpy as np
from scipy.signal import butter, sosfilt
SR = 44100; rms = lambda x: float(np.sqrt((x ** 2).mean()))


def score(seconds, dread, seed=41):
    n = int(seconds * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed); f_ = lambda x, f, k, o=2: sosfilt(butter(o, f, k, fs=SR, output="sos"), x, axis=0)

    def waver(p, q, ph, floor):   # two slow unrelated swells, so it never repeats on a beat
        w = .5 + .25 * np.sin(2 * np.pi * t / p + ph) + .25 * np.sin(2 * np.pi * t / q + 2 * ph); return floor + (1 - floor) * w ** 1.6

    def tone(f, det):   # a soft reed: a few harmonics, each side a hair apart so it beats slowly
        return np.stack([sum(g * np.sin(2 * np.pi * h * (f + s * det) * t + r.uniform(0, 6.28)) for h, g in ((1, 1), (2, .45), (3, .22), (4, .1))) for s in (-1, 1)], 1)
    noise = r.standard_normal((n, 2)); rumble = f_(f_(noise, 32, "high"), 85, "low", 4); body = f_(f_(noise, 85, "high"), 210, "low", 4)
    k = int(.35 * SR); slow = np.interp(t, np.arange(0, seconds + 1, .7), r.uniform(.55, 1, len(np.arange(0, seconds + 1, .7))))   # the rumble rolls
    rumble = (rumble / rms(rumble) + .35 * body / rms(body)) * (slow * waver(19.3, 31.7, .4, .12))[:, None]
    unit = lambda x: x / rms(x); d = np.clip(dread(t), 0, 1)
    hum = unit(tone(49, .05)) * waver(23.9, 37.1, 2.1, .1)[:, None] + .7 * unit(tone(73.42, .07)) * waver(29.3, 17.7, 4.0, 0)[:, None] + .45 * unit(tone(98, .11)) * waver(13.7, 41.3, 5.2, 0)[:, None]
    uneasy = (.55 * unit(tone(103.83, .16)) * waver(16.1, 27.3, 1.0, .25)[:, None] + .35 * unit(tone(116.54, .13)) * waver(21.7, 12.9, 3.3, .1)[:, None]) * d[:, None]   # a half step above the hum: they grind
    return unit(rumble) * .9 + hum + uneasy


def answer(seconds, notes):
    """The ship as the other player: one long low note at a time, changed as she finishes a sentence. notes = [(at_s, hz)], the first at 0. Unit level; the caller shapes it to her voice.
    Warm rather than deep (65 to 400 Hz), to fill in underneath a light voice."""
    n = int(seconds * SR); out = np.zeros((n, 2)); r = np.random.default_rng(7); X = 1.6
    for (a, f), b in zip(notes, [x[0] for x in notes[1:]] + [seconds]):
        i, j = int(a * SR), min(n, int((b + X) * SR)); t = np.arange(j - i) / SR; e = np.sin(np.clip(t / X, 0, 1) * np.pi / 2) if a else np.ones(j - i)
        if b < seconds: e = e * np.cos(np.clip((t - (b - a)) / X, 0, 1) * np.pi / 2)
        for c, s in enumerate((-1, 1)):
            out[i:j, c] += e * sum(g * np.sin(2 * np.pi * h * (f + s * .06) * t + r.uniform(0, 6.28)) for h, g in ((.5, .35), (1, 1), (2, .6), (3, .35), (4, .15)))
    return out / rms(out)
