"""Iodine vapour for the figures of P5, Chapter 8: the measured spectrum and its bands, and the two valleys, the clouds and
the weights that figs/P5/_p5_iodine_compute.py has computed.

    nm, cross = seen()                  the measured cross section, cm2 for one molecule
    k, s = vapour(295, spread=3)        the computed spectrum, on wavenumbers, without a scale
    cold, hot = bands(0), bands(1)      {v': wavenumber of the maximum}
    r, low, up = valleys()              the curves in cm-1, each from its own floor
"""

import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parents[2] / "data" / "P5" / "iodine-steps"
FLOOR, GROUND, END = 15769.01, 107.10, 20043.86        # cm-1: floor to floor, lowest level, end above the lowest level
ATOM = 7603.15                                         # cm-1, the second level of the iodine atom
WARM = 1.438776877                                     # K for a wave in a centimetre


def _rows(name):
    with open(HERE / name) as f:
        return list(csv.DictReader(f))


def _column(rows, name):
    return np.array([float(r[name]) for r in rows])


def seen(first=400, last=700):
    rows = [r for r in _rows("extract/spectrum.csv") if first <= float(r["wavelength_nm"]) <= last]
    return _column(rows, "wavelength_nm"), _column(rows, "cross_section_cm2")


def bands(lower=0, height=False):
    return {int(r["v_upper"]): (1e7 / float(r["wavelength_nm"]), float(r["cross_section_cm2"])) if height else 1e7 / float(r["wavelength_nm"])
            for r in _rows("extract/bands.csv") if int(r["v_lower"]) == lower}


def valleys():
    rows = _rows("extract/computed-curves.csv")
    return _column(rows, "distance_pm"), _column(rows, "lower_per_cm"), _column(rows, "upper_per_cm")


def clouds():
    rows = _rows("extract/computed-clouds.csv")
    return {k: _column(rows, k) for k in rows[0]}


def lower(v):
    x = v + 0.5
    return 214.502 * x - 0.6147 * x * x


def upper(v):
    """The level v of the upper valley above its floor (4 <= v <= 50, and good below)."""
    x = v + 0.5
    return 125.697 * x - 0.7642 * x**2 - 0.00178 * x**3 - 0.0000738 * x**4 + 0.00000103 * x**5


def turn_upper(v):
    x = v + 0.5
    return 0.029039 - 0.0001582 * x - 3.36e-7 * x**2 - 4.78e-8 * x**3 + 3.26e-10 * x**4


def turn_lower(v):
    return 0.037372 - 0.0001138 * (v + 0.5)


def vapour(T=295.0, first=15000.0, last=26000.0, step=2.0, spread=3.0):
    """The absorption of the row for all lower states up to 7, computed. Each band has its foot to the red from the turning,
    and a bell with the standard deviation spread, in cm-1, from the instrument or the neighbours."""
    k = np.arange(float(first), last, step)
    s = np.zeros_like(k)
    levels = np.array([upper(v) for v in range(60)])
    share = [math.exp(-WARM * (lower(a) - lower(0)) / T) for a in range(40)]
    for r in _rows("extract/computed-weights.csv"):
        a, e, w = int(r["v_lower"]), float(r["above_the_upper_floor_per_cm"]), float(r["weight"])
        place = FLOOR + e - lower(a)
        if not first < place < last:
            continue
        v = int(np.argmin(np.abs(levels[:55] - e)))
        b1, b0 = turn_upper(v) if e < levels[54] else 0.015, turn_lower(a)
        foot = T / WARM * (b0 - b1) / b0
        j = np.searchsorted(k, place, side="right")
        s[:j] += share[a] / sum(share) * w * place * np.exp(-(place - k[:j]) / foot) / foot
    n = int(6 * spread / step) + 1
    bell = np.exp(-((np.arange(-n, n + 1) * step) ** 2) / 2 / spread**2)
    return k, np.convolve(s, bell / bell.sum(), "same")


def factor(k, s):
    """The one factor that brings the computed curve to the measured one, from 510 to 600 nm."""
    nm, y = seen(510, 600)
    return y.sum() / np.interp(1e7 / nm, k, s).sum()


__all__ = ["ATOM", "END", "FLOOR", "GROUND", "bands", "clouds", "factor", "lower", "seen", "turn_lower", "turn_upper", "upper", "valleys", "vapour"]
