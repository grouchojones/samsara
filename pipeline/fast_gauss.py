"""scipy's gaussian_filter1d (mode "nearest"), done by FFT: the same numbers, minutes faster on long beds with wide filters.
    import prelude_wind_v2_smooth as V, fast_gauss; fast_gauss.use(V)      checks itself against scipy first
"""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.signal import oaconvolve


def fast(x, sigma, mode="nearest", truncate=4.0):
    r = int(truncate * float(sigma) + .5)
    if r < 200 or x.ndim > 1: return gaussian_filter1d(x, sigma, mode=mode, truncate=truncate)
    if mode != "nearest": raise ValueError(mode)
    k = np.exp(-.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    return oaconvolve(np.pad(x, r, mode="edge"), k, mode="valid")


def use(module):
    x = np.random.default_rng(1).standard_normal(120000) ** 2
    a, b = gaussian_filter1d(x, 1543.5, mode="nearest", truncate=3), fast(x, 1543.5, truncate=3)
    err = float(np.abs(a - b).max() / a.max()); assert err < 1e-10, err
    module.gaussian_filter1d = fast; return err
