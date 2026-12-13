"""Prelude wind v2, smoothed - Skaligo bight. Same layers, levels, noise and timings as prelude_wind_v2.py,
without its stutters and jumps.
Usage: python prelude_wind_v2_smooth.py NARRATION.wav OUTDIR
Writes wind-stem.wav and voice-stem.wav (24-bit, generator level; they sum to the mix).
Times are mix time M = N (narration time) + PRE."""
import sys
import numpy as np, soundfile as sf
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.signal import butter, sosfilt, sosfiltfilt

SR = 44100; PRE = 14.0; POST = 7.0
CTL = 100                          # control curves are drawn at 100 Hz, then interpolated
# Box's gate. One slow dip per line. The fall starts early, so the wind is already down when she speaks.
HOLD, ATTACK, RELEASE = 1.0, 1.0, 1.5


def filt(x, kind, f, order=2): return sosfilt(butter(order, f, btype=kind, fs=SR, output='sos'), x, axis=0)


def env(keys, t):
    """Smooth monotone curve through the keyframes: no corners, no overshoot."""
    k = np.array(keys, float); return PchipInterpolator(k[:, 0], k[:, 1])(np.clip(t, k[0, 0], k[-1, 0]))


def slow(n, cut, seed):
    y = filt(np.random.default_rng(seed).standard_normal(n), 'low', cut); return y / np.abs(y).max()


def steady(x, sigma, amount=1.0):
    """Even out the random short-term level of a noise layer. Its tone and its overall level stay the same."""
    p = gaussian_filter1d((x ** 2).mean(1), sigma * SR, mode='nearest', truncate=3)
    y = x * ((p.mean() / np.maximum(p, p.mean() * 1e-4)) ** (amount / 2))[:, None]
    return y * np.sqrt((x ** 2).mean() / (y ** 2).mean())


def steady_bands(x, edges, sigma=0.035):
    """steady() on each band by itself, so the deep rumble cannot drag the audible wash up and down."""
    rest, out = x, 0
    for f in edges:
        low = sosfiltfilt(butter(2, f, btype='low', fs=SR, output='sos'), rest, axis=0)
        out = out + steady(steady(low, sigma), sigma); rest = rest - low
    return out + steady(steady(rest, sigma), sigma)


def swell_curve(t, period=12.5, seed=3):
    """The surf's swell: 12.5 s on average, each wave a little different, no corner at the crest."""
    r = np.random.default_rng(seed); n = int(t[-1] / period) + 3
    edge = np.concatenate([[0], np.cumsum(period * (1 + r.uniform(-0.12, 0.12, n)))])
    th = 2 * np.pi * PchipInterpolator(edge, np.arange(n + 1))(t)
    crest = PchipInterpolator(edge, r.uniform(0.85, 1.1, n + 1))(t)
    s = ((1 - np.cos(th + 0.35 * np.sin(th))) / 2) ** 2 * crest   # rises a little faster than it falls
    return s * (1 / 3) / s.mean()                                  # same average as the v2 swell


def voice_gate(x, n):
    """1 while Box speaks a line, 0 in the long gaps; slow and smooth between."""
    h = SR // CTL; m = len(x) // h
    db = 10 * np.log10((x[:m * h].reshape(m, h) ** 2).mean(1) + 1e-12)
    on = np.flatnonzero(db > np.percentile(db, 95) - 30)
    c = int(n / h) + 2; g = np.zeros(c); last = on[0]; spans = [[on[0], on[0]]]
    for i in on[1:]:
        if i - last > HOLD * CTL: spans.append([i, i])
        spans[-1][1] = last = i
    tc = np.arange(c); o = PRE * CTL
    for a, b in spans:
        up = np.clip((tc - (o + a - ATTACK * CTL)) / (ATTACK * CTL), 0, 1)
        dn = np.clip(1 - (tc - (o + b + HOLD * CTL)) / (RELEASE * CTL), 0, 1)
        s = lambda u: u * u * (3 - 2 * u)
        g = np.maximum(g, s(up) * s(dn))
    g = gaussian_filter1d(g, 0.12 * CTL, mode='nearest')
    return np.interp(np.arange(n) / h, tc, g)


def build(narr):
    T = PRE + len(narr) / SR + POST; N = int(T * SR); t = np.arange(N) / SR
    M = lambda n: n + PRE
    # air: one breath curve for the whole cue
    A = env([(0, 0), (3, 0.35), (7, 0.6), (10, 0.4), (12.5, 0.5), (M(1.0), 0.35),
             (M(49.4), 0.35), (M(50.2), 0.55), (M(53.8), 0.5), (M(55.5), 0.5),   # after "caught their sails", a soft lift
             (M(56.5), 0.42), (M(58.0), 0.05), (M(68.1), 0.05),                   # "Nothing moved": stillness, over 1.5 s
             (M(69.5), 0.15), (T - 3, 0.4), (T, 0)], t)
    A = A * (1 + 0.15 * slow(N, 0.25, 1))
    rng = np.random.default_rng(5)
    air = filt(rng.standard_normal((N, 2)), 'band', [120, 1800]) * np.maximum(A, 0)[:, None] ** 1.5 * 0.05

    # surf: soft and far, a long slow wash with no break
    brown = filt(np.cumsum(rng.standard_normal((N, 2)), 0), 'high', 25)
    surf = filt(brown, 'low', 420); surf /= np.abs(surf).max()
    surf = steady_bands(surf, (55, 120))
    ends = env([(0, 0), (4, 1), (T - 3, 1), (T, 0)], t)
    surf *= ((0.035 + 0.03 * swell_curve(t)) * ends)[:, None]

    # the keening: one faint, high, airy band. Rises only when the air rises.
    F0 = 1318.5   # provisional: retune to the theme's tonic when Adrian's track is chosen
    k = rng.standard_normal((N, 2))
    keen = filt(k, 'band', [F0 * 0.993, F0 * 1.007]) + 0.7 * filt(k[:, ::-1], 'band', [F0 * 1.003 * 0.993, F0 * 1.003 * 1.007])
    keen /= np.abs(keen).max()
    keen = steady(keen, 0.02)
    x = (A - 0.3) / 0.3; soft = 0.06 * np.logaddexp(0, x / 0.06)             # a soft knee in place of the threshold
    K = np.maximum(soft - 0.06 * np.logaddexp(0, (soft - 1) / 0.06), 0) ** 1.5 * (1 + 0.3 * slow(N, 0.15, 9))
    keen *= (K * 0.006)[:, None]

    g = voice_gate(narr, N)
    bed = (air + keen) * (10 ** (-6 * g / 20))[:, None] + surf * (10 ** (-3 * g / 20))[:, None]
    voice = np.zeros(N); i0 = int(PRE * SR); voice[i0:i0 + len(narr)] = narr
    return bed, voice, dict(air=air * (10 ** (-6 * g / 20))[:, None], surf=surf * (10 ** (-3 * g / 20))[:, None],
                            keen=keen * (10 ** (-6 * g / 20))[:, None], A=A, K=K, gate=g)


if __name__ == "__main__":
    x, sr = sf.read(sys.argv[1]); assert sr == SR, sr
    bed, voice, _ = build(x if x.ndim == 1 else x.mean(1)); out = sys.argv[2]
    sf.write(f"{out}/wind-stem.wav", bed, SR, subtype="PCM_24")
    sf.write(f"{out}/voice-stem.wav", np.stack([voice, voice], 1), SR, subtype="PCM_24")
    print("duration", round(len(bed) / SR, 2))
