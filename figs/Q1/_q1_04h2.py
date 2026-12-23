"""The real curve of H2 for the figures of Q1, Chapter 4: the points of Pachucki (data/P1/pachucki-2010) with a smooth curve through them, and its levels.

The levels solve the wave equation of the two nuclei on a table of equal places (the sinc functions of Colbert and Miller). Energies are per centimetre above the lowest point, lengths in pm.
"""

import numpy as np
from _q1_04 import rows

BOHR, CM = 52.917721, 219474.6313632
_t = rows("P1", "pachucki-2010", "extract", "h2-curve.csv")
_r = np.array([float(x["r_bohr"]) for x in _t])
_y = np.array([float(x["E_hartree"]) for x in _t]) - 1 / _r
_n, _h = len(_r), np.diff(_r)
_A, _b = np.eye(_n), np.zeros(_n)
for _i in range(1, _n - 1):
    _A[_i, _i - 1:_i + 2] = _h[_i - 1], 2 * (_h[_i - 1] + _h[_i]), _h[_i]
    _b[_i] = 6 * ((_y[_i + 1] - _y[_i]) / _h[_i] - (_y[_i] - _y[_i - 1]) / _h[_i - 1])
_m = np.linalg.solve(_A, _b)


def _curve(x):
    """The energy in hartree at the distance x in bohr; far out the pull falls with the sixth power."""
    x = np.asarray(x, float)
    t = np.minimum(x, _r[-1])
    i = np.clip(np.searchsorted(_r, t) - 1, 0, _n - 2)
    w = _h[i]
    a, b = (_r[i + 1] - t) / w, (t - _r[i]) / w
    y = a * _y[i] + b * _y[i + 1] + ((a ** 3 - a) * _m[i] + (b ** 3 - b) * _m[i + 1]) * w * w / 6 + 1 / t
    return np.where(x <= _r[-1], y, -1 - 6.499 / x ** 6)


_g = np.linspace(1.35, 1.45, 4001)
LOW = float(_curve(_g).min())
BEST = float(_g[_curve(_g).argmin()]) * BOHR
DEEP = (-1 - LOW) * CM


def valley(pm):
    """The energy per centimetre above the lowest point at a distance in pm."""
    return (_curve(np.asarray(pm, float) / BOHR) - LOW) * CM


def levels(mass, places=500, end=20.0):
    """The levels per centimetre above the lowest point, for the reduced mass in units of the electron mass."""
    x = np.linspace(0.2, end, places + 2)[1:-1]
    d = np.arange(places)[:, None] - np.arange(places)[None, :]
    e = np.where(d == 0, 1, d)
    kin = np.where(d == 0, np.pi ** 2 / 3, 2.0 / e ** 2 * (-1.0) ** d) / (2 * mass * (x[1] - x[0]) ** 2)
    w = np.linalg.eigvalsh(kin + np.diag(_curve(x)))
    return (w[w < -1] - LOW) * CM


PROTON, DEUTERON, TRITON = 1836.152673, 3670.482968, 5496.921535
H2 = levels(PROTON / 2)
STEPS = np.diff(H2)
assert len(H2) == 15 and round(BEST, 2) == 74.14 and round(DEEP) == 38293
assert round(H2[0]) == 2180 and round(STEPS[0]) == 4163 and round(STEPS[-1]) == 619
