"""Moaning wind: narrow bands of noise whose pitch glides up and down with the gusts.
Little hiss, so it does not read as surf. From Amphetamine's pipeline/wind.py; changes for Samsara:
the gusts are passed in (0 to 1, one value per sample) instead of drawn at random, they may fall to nothing,
`pitch` moves all the voices together, the pitch wander is a smooth curve instead of straight lines,
and `even` calms the flutter.
"""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter, sosfilt, sosfiltfilt

# base pitch, glide with the gust, bandwidth Hz, level. Intervals are deliberately not a chord.
VOICES = ((168, 95, 7, 1.0), (243, 150, 9, .6), (391, 210, 14, .22))


def moan(gust, sr, db, seed, pitch=1.0, voices=VOICES, air_level=.28, even=.6):
    """Stereo wind following `gust`; `db` is its RMS where the gust is over half.
    `even` (0 to 1) takes out that share of each voice's random flutter; 0 is Amphetamine's sound."""
    rng = np.random.default_rng(seed); n = len(gust); t = np.arange(n) / sr; out = np.zeros((n, 2))
    knots = np.arange(0, n / sr + 3.4, 1.7)
    for f0, glide, bw, lev in voices:
        wander = PchipInterpolator(knots, rng.uniform(-.05, .05, len(knots)))(t)
        f = sosfiltfilt(butter(1, 1.2, fs=sr, output="sos"), pitch * (f0 + glide * gust) * (1 + wander))
        ph = 2 * np.pi * np.cumsum(f) / sr
        k = 100  # build the slow noise at a low rate, then interpolate up
        m = n // k + 3; lows = butter(2, bw, fs=sr / k, output="sos")
        for c in (0, 1):
            z = [np.interp(np.arange(n) / k, np.arange(m), sosfilt(lows, rng.standard_normal(m + 400))[400:]) for _ in (0, 1)]
            y = z[0] * np.cos(ph) - z[1] * np.sin(ph)
            if even:  # each voice's own short-term level, measured at a low rate
                q = (y[:n // k * k] ** 2).reshape(-1, k).mean(1); q = gaussian_filter1d(q, .07 * sr / k, mode="nearest")
                q = np.interp(np.arange(n), np.arange(len(q)) * k + k / 2, q); y = y * (q.mean() / np.maximum(q, q.mean() * 1e-4)) ** (even / 2)
            out[:, c] += lev * y / y.std() * gust ** (1.2 if f0 < 200 else 1.8)
    for c in (0, 1):  # a little dark air beneath, for body only
        air = sosfilt(butter(2, 240, fs=sr, output="sos"), rng.standard_normal(n))
        out[:, c] += air_level * air / air.std() * gust ** 1.5
    out = sosfilt(butter(2, 70, "high", fs=sr, output="sos"), out, axis=0)
    return out / np.sqrt((out[gust > .5] ** 2).mean()) * 10 ** (db / 20)
