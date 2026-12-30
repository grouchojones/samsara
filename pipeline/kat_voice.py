"""Kat's voice after recording: lowered 2.5 semitones, her standard depth.
kat(x) is also 6 percent slower: Chapter 1 only (director, 2026-12-30: "this slow mode is only for this chapter"). From Chapter 2 on she is brisk: kat(x, slower=False).
1.05 semitones by tape speed, which is what slows her; 1.45 by pitch with the size of the voice kept; then 3 dB at 180 Hz and a light peak limit.
Needs ffmpeg with rubberband on the PATH. x: mono, 44.1 kHz.
"""
import subprocess, tempfile
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.ndimage import maximum_filter1d, uniform_filter1d
from scipy.signal import *
SR = 44100
db = lambda q: 10 ** (q / 20)


def bell(x,f0,gain,Q):
    from scipy.signal import lfilter
    A=10**(gain/40); w0=2*np.pi*f0/SR; al=np.sin(w0)/2/Q; c=np.cos(w0); return lfilter(np.array([1+al*A,-2*c,1-al*A])/(1+al/A),np.array([1+al/A,-2*c,1-al/A])/(1+al/A),x)


def kat(x, slower=True):
    f, g = 2 ** (-1.05 / 12), 2 ** (-1.45 / 12); tempo = "1" if slower else f"{1 / f:.6f}"
    with tempfile.TemporaryDirectory() as d:
        a, b = Path(d, "a.wav"), Path(d, "b.wav"); sf.write(a, x, SR, subtype="FLOAT")
        subprocess.run(["ffmpeg", "-v", "error", "-i", str(a), "-af", f"asetrate={round(SR * f)},aresample={SR},rubberband=tempo={tempo}:pitch={g:.6f}:formant=preserved:pitchq=quality", "-c:a", "pcm_f32le", str(b)], check=True)
        z = sf.read(b)[0]
    z = bell(z, 180, 3.0, .8); c = np.sqrt(np.mean(np.sort(z ** 2)[len(z) // 2:])) * db(11); k = round(.006 * SR)
    return z * uniform_filter1d(np.minimum(1, c / np.maximum(maximum_filter1d(np.abs(z), 2 * k + 1), 1e-9)), k)
