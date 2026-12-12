"""Prelude wind sketch v1 - Skaligo bight. Procedural wind sequenced to Box's opening take.
Usage: python3 prelude_wind.py NARRATION.wav OUTDIR
All cue times below are in MIX time = narration time + PRE (pre-roll)."""
import sys, numpy as np, wave
from scipy.signal import butter, sosfilt, lfilter

SR = 44100
PRE = 14.0    # cold open: the wind plays alone before Box's file starts
D = PRE - 6.0  # shift applied to cue times written against a 6 s pre-roll
POST = 6.5
rng = np.random.default_rng(7)

def read_wav(p):
    w = wave.open(p, 'rb'); n = w.getnframes(); ch = w.getnchannels()
    x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32) / 32768
    if ch > 1: x = x.reshape(-1, ch).mean(1)
    return x

def write_wav(p, x):
    x = np.clip(x, -1, 1); w = wave.open(p, 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((x * 32767).astype(np.int16).tobytes()); w.close()

def bp(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], btype='band', fs=SR, output='sos'), x)
def lp(x, f, order=2): return sosfilt(butter(order, f, btype='low', fs=SR, output='sos'), x)
def hp(x, f, order=2): return sosfilt(butter(order, f, btype='high', fs=SR, output='sos'), x)

def env(keys, t):
    k = np.array(keys, dtype=float); return np.interp(t, k[:, 0], k[:, 1])

def smooth_noise(n, cutoff, seed):
    r = np.random.default_rng(seed).standard_normal(n)
    y = lp(r, cutoff, 2); return y / (np.abs(y).max() + 1e-9)

def pan(x, p):  # p in [-1,1], equal power
    a = (np.asarray(p) + 1) * np.pi / 4
    return np.stack([x * np.cos(a), x * np.sin(a)], 1)

narr = read_wav(sys.argv[1]); out = sys.argv[2]
T = PRE + len(narr) / SR + POST; N = int(T * SR); t = np.arange(N) / SR

# ---- GUST CURVE g(t): the wind's performance, keyed to the lines (mix time) ----
PREROLL = [(0,0.0),(1.5,0.0),(2.5,0.08),(4.5,0.30),(6.5,0.56),(7.6,0.50),(9.8,0.26),   # phrase 1: slow inhale, exhale
           (10.6,0.24),(11.8,0.44),(12.8,0.36),(14.0,0.30)]                              # phrase 2: smaller, settles as Box enters
BODY = [(15.0,0.30),(15.8,0.42),(16.6,0.32),
     (17.6,0.30),(18.2,0.52),(18.8,0.34),
     (21.7,0.33),(23.1,0.33),(26.1,0.36),(26.8,0.58),(27.6,0.40),
     (34.2,0.40),(34.8,0.50),(35.3,0.40),(40.4,0.40),(41.3,0.55),(42.2,0.42),
     (47.2,0.42),(48.0,0.50),(48.5,0.44),(52.4,0.46),(53.0,0.55),(53.6,0.48),
     (55.3,0.55),(55.6,0.92),(56.3,0.80),(59.8,0.75),(61.7,0.60),
     (62.7,0.30),(63.2,0.09),(73.99,0.10),
     (74.5,0.15),(77.0,0.55)]
G = PREROLL + [(a + D, b) for a, b in BODY] + [(T-2.0,0.50),(T,0.0)]
g = env(G, t)
g = np.clip(g * (1 + 0.22 * smooth_noise(N, 0.35, 1) + 0.07 * smooth_noise(N, 4.0, 2) * g), 0, 1)
lag = int(0.35 * SR)                                   # gust fronts travel left -> right (the Freezer is to the left)
gL = g; gR = np.concatenate([np.full(lag, g[0]), g[:-lag]]) * 0.9

freezer = env([(0,0.35),(25.4+D,0.35),(26.4+D,1.0),(T,1.0)], t)     # low moan arrives with "down from the Freezer"
sand_en = env([(0,0.15),(48.5+D,0.25),(49.5+D,1.0),(63.2+D,0.5),(T,0.4)], t)
sing_en = env([(0,0),(34.0+D,0),(35.0+D,1.0),(62.6+D,1.0),(63.0+D,0),(T,0)], t)  # Walkers' tubes sing only while they stand in the wind

def wind_channel(gc, seed):
    r = np.random.default_rng(seed)
    common = r.standard_normal(N); own = np.random.default_rng(seed+50).standard_normal(N)
    w = 0.6 * common + 0.8 * own
    low  = bp(w, 45, 180)   * freezer * (0.08 + 0.92 * gc) * 1.6
    mid  = bp(w, 180, 1000) * gc ** 1.1 * 0.9
    high = bp(w, 1000, 4500) * gc ** 1.8 * 0.55
    air  = bp(w, 4500, 10000) * gc ** 2.6 * 0.25
    return low + mid + high + air

wind = np.stack([wind_channel(gL, 11), wind_channel(gR, 12)], 1)

# the Walkers' tubes: wind across open tube ends (closed-pipe odd partials), D and A
def tube(f, seed):
    w = np.random.default_rng(seed).standard_normal(N)
    y = sum(bp(w, f*k*0.995, f*k*1.005, 2) * a for k, a in [(1,1.0),(3,0.35)])
    return y / (np.abs(y).max() + 1e-9)
s_amp = sing_en * np.clip((g - 0.38) / 0.5, 0, 1) ** 2
sing = pan(tube(587.3, 21) * s_amp * 0.05, -0.2) + pan(tube(880.0, 22) * s_amp * 0.035, 0.3)

# sand: grains whose density follows the gust
dens = 900 * sand_en * g ** 2
grains = (rng.random((N, 2)) < (dens / SR)[:, None]).astype(np.float32) * rng.choice([-1, 1], (N, 2))
sand = np.stack([bp(grains[:, c], 3000, 9000) for c in range(2)], 1) * 0.5

# the bight: each muted wave breaks along a curved shore, so the break travels across the stereo field
# and the ends of the curve are farther away (darker, quieter, later). Pack ice damps it: no crash.
sea = np.zeros((N, 2))
def swish(dur, lo, hi, att, dec):
    tt = np.arange(int(dur * SR)) / SR
    e = np.minimum(tt / att, 1) * np.exp(-np.maximum(tt - att, 0) / dec)
    return bp(rng.standard_normal(len(tt)), lo, hi) * e
POINTS = [(-0.85, 0.9), (-0.5, 0.45), (-0.15, 0.1), (0.2, 0.0), (0.5, 0.35), (0.85, 0.85)]  # (pan, distance 0 near..1 far)
wave_t = 1.0
while wave_t < T - 3:
    for k, (p, d) in enumerate(POINTS):
        at = wave_t + 0.45 * k + 0.4 * d
        y = swish(3.5, 80, 1800 - 1300 * d, 0.7, 1.4) * (1 - 0.75 * d)
        i = int(at * SR); y = y[:max(0, N - i)]; sea[i:i+len(y)] += pan(y, p)
    near = swish(4.0, 1500, 6000, 1.2, 1.6) * 0.35          # foam drawing back over sand, close and centre
    i = int((wave_t + 1.6) * SR); near = near[:max(0, N - i)]; sea[i:i+len(near)] += pan(near, 0.1)
    wave_t += rng.uniform(11.5, 14.5)
fade_in = np.clip(t / 2.5, 0, 1)
sea *= (0.11 * fade_in)[:, None]

# the wind as instrument: a breathy, vowel-like band whose centre rises and falls with the gust
CENT = np.linspace(240, 820, 9)
src = np.random.default_rng(31).standard_normal((N, 2))
cent = 260 + 520 * g
voice_band = np.zeros((N, 2))
for c in CENT:
    w_c = np.exp(-0.5 * ((cent - c) / 70) ** 2)
    for ch in range(2):
        voice_band[:, ch] += bp(src[:, ch], c * 0.88, c * 1.12) * w_c
voice_band *= (g ** 1.3 * 0.55)[:, None]

# discrete events
ev = np.zeros((N, 2))
def place(x, at, p, gain):
    i = int(at * SR); x = x[:max(0, min(len(x), N - i))]
    ev[i:i+len(x)] += pan(x * gain, p)

def ice(f):  # free-bar modes: glassy, distant
    tt = np.arange(int(1.2 * SR)) / SR; d = rng.uniform(0.25, 0.5)
    y = sum(np.sin(2*np.pi*f*m*tt) * np.exp(-tt * m**0.5 / d) * a for m, a in [(1,1),(2.76,.5),(5.40,.25),(8.93,.1)])
    return lp(y, 2500)
for at, f, p in [(8.6, 520, 0.55), (22.2+D, 610, -0.4), (71.25+D, 470, 0.25)]:
    y = ice(f); place(y, at, p, 0.035)
    place(lp(y, 1200), at + 0.38, -p * 0.8, 0.011)   # echo off the far edge of the pack ice

def knock(dist):  # one Walker joint: hollow tube knock + click; dist 0 near .. 1 far
    tt = np.arange(int(0.25 * SR)) / SR
    y = (np.sin(2*np.pi*rng.uniform(290,340)*tt)*np.exp(-tt/0.05) + 0.6*np.sin(2*np.pi*rng.uniform(720,800)*tt)*np.exp(-tt/0.03))
    c = bp(rng.standard_normal(len(tt)), 1200, 4000) * np.exp(-tt / 0.006) * 0.8
    y = y + c
    return lp(y, 6000 - 4800 * dist)
def legs(at, p, dist, gain, n=3):
    for k in range(n): place(knock(dist), at + k * rng.uniform(0.06, 0.11), p, gain * rng.uniform(0.7, 1.0))

legs(15.3+D, -0.3, 0.1, 0.10, 5)                              # "unpacked her machines" (in the gap after L01)
x = 35.5 + D                                                     # L06: legs rise and fall, slow and uneven
while x < 57.4 + D:
    legs(x, rng.uniform(-0.4, 0.2), 0.25, 0.06, rng.integers(2, 4)); x += rng.uniform(0.6, 1.1)
x = 57.4 + D                                                 # the run: faster, sweeping right and away
while x < 63.0 + D:
    u = (x - 57.4 - D) / 5.6
    legs(x, -0.2 + 1.1 * u, 0.25 + 0.7 * u, 0.07 * (1 - 0.85 * u), rng.integers(2, 4)); x += rng.uniform(0.22, 0.34)

def sail(gain):  # canvas snap, then flutter
    tt = np.arange(int(1.6 * SR)) / SR
    snap = bp(rng.standard_normal(len(tt)), 150, 2500) * np.exp(-tt / 0.06)
    flut = bp(rng.standard_normal(len(tt)), 200, 1500) * (np.sin(2*np.pi*15*tt) ** 2) * np.exp(-tt / 0.7) * 0.5
    return (snap + flut) * gain
for at, p in [(55.55+D, -0.45), (56.65+D, 0.05), (57.35+D, 0.5)]:  # "caught their sails" / "One by one"
    place(sail(1.0), at, p, 0.12)

# ---- voice, and ducking of the wind under it ----
voice = np.zeros(N); i0 = int(PRE * SR); voice[i0:i0+len(narr)] = narr
v = np.abs(voice); ve = lfilter([1 - np.exp(-1/(0.4*SR))], [1, -np.exp(-1/(0.4*SR))], v)
active = np.clip(ve / 0.02, 0, 1)
duck = 10 ** (-5.0 * active / 20)

solo = env([(0,1.45),(12.5,1.45),(15.0,1.0),(T,1.0)], t)   # the wind is the soloist until Box enters
wind_bus = (wind * 0.32 + voice_band * 0.32 + sing + sand) * (duck * solo)[:, None]
fx_bus = sea + ev * (10 ** (-2.0 * active / 20))[:, None]
wind_stem = wind_bus + fx_bus
mix = wind_stem + np.stack([voice, voice], 1) * 0.95
pk = np.abs(mix).max(); mix /= pk / 0.89; wind_stem /= pk / 0.89
write_wav(f"{out}/wind-stem.wav", wind_stem)
write_wav(f"{out}/mix-raw.wav", mix)
print("duration", round(T, 2), "s")
