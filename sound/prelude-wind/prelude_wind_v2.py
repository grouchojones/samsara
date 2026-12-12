"""Prelude wind v2 - Skaligo bight. Restraint: a soft beach and one faint keening.
Usage: python3 prelude_wind_v2.py NARRATION.wav OUTDIR
Times are mix time M = N (narration time) + PRE."""
import sys, numpy as np, wave
from scipy.signal import butter, sosfilt, lfilter
SR = 44100; PRE = 14.0; POST = 7.0
def read_wav(p):
    w = wave.open(p, 'rb'); x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x.reshape(-1, w.getnchannels()).mean(1)
def write_wav(p, x):
    w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
def filt(x, kind, f, order=2): return sosfilt(butter(order, f, btype=kind, fs=SR, output='sos'), x, axis=0)
def env(keys, t): k = np.array(keys, float); return np.interp(t, k[:, 0], k[:, 1])
def slow(n, cut, seed):
    y = filt(np.random.default_rng(seed).standard_normal(n), 'low', cut); return y / np.abs(y).max()

narr = read_wav(sys.argv[1]); out = sys.argv[2]
T = PRE + len(narr) / SR + POST; N = int(T * SR); t = np.arange(N) / SR
M = lambda n: n + PRE

# air: one breath curve for the whole cue. Gentle; never on a line, only in the gaps.
A = env([(0,0),(3,0.35),(7,0.6),(10,0.4),(12.5,0.5),(M(1.0),0.35),
         (M(49.4),0.35),(M(50.2),0.55),(M(53.8),0.5),(M(55.5),0.5),           # after "caught their sails", a soft lift
         (M(56.7),0.4),(M(57.3),0.05),(M(68.1),0.05),                           # "Nothing moved": stillness
         (M(69.5),0.15),(T-3,0.4),(T,0)], t)
A = A * (1 + 0.15 * slow(N, 0.25, 1))

rng = np.random.default_rng(5)
w = rng.standard_normal((N, 2))
air = filt(w, 'band', [120, 1800]) * A[:, None] ** 1.5 * 0.05

# surf: soft and far. Pack ice damps the swell, so a long slow wash and no break.
brown = filt(np.cumsum(rng.standard_normal((N, 2)), 0), 'high', 25)
surf = filt(brown, 'low', 420); surf /= np.abs(surf).max()
ph = (t % 12.5) / 12.5; swell = np.where(ph < 0.4, ph / 0.4, 1 - (ph - 0.4) / 0.6) ** 2
surf *= (0.035 + 0.03 * swell)[:, None] * np.clip(t / 4, 0, 1)[:, None] * env([(0,1),(T-3,1),(T,0)], t)[:, None]

# the keening: one faint, high, airy band (not a sine). Felt more than heard. Rises only when the air rises.
F0 = 1318.5   # provisional: retune to the theme's tonic when Adrian's track is chosen
k = rng.standard_normal((N, 2))
keen = filt(k, 'band', [F0 * 0.993, F0 * 1.007]) + 0.7 * filt(k[:, ::-1], 'band', [F0 * 1.003 * 0.993, F0 * 1.003 * 1.007])
keen /= np.abs(keen).max()
K = np.clip((A - 0.3) / 0.3, 0, 1) ** 1.5 * (1 + 0.3 * slow(N, 0.15, 9))
keen *= (K * 0.006)[:, None]

# Box, and the bed tucked well under her
voice = np.zeros(N); i0 = int(PRE * SR); voice[i0:i0+len(narr)] = narr
a = np.exp(-1 / (0.5 * SR)); ve = lfilter([1 - a], [1, -a], np.abs(voice))
duck = 10 ** (-6.0 * np.clip(ve / 0.02, 0, 1) / 20)
bed = (air + keen) * duck[:, None] + surf * (10 ** (-3.0 * np.clip(ve / 0.02, 0, 1) / 20))[:, None]
mix = bed + np.stack([voice, voice], 1)
write_wav(f"{out}/wind-stem.wav", bed); write_wav(f"{out}/mix-raw.wav", mix)
print("duration", round(T, 2))
