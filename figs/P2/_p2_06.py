"""Shared by the figures of P2, Chapter 6: the colours of the chapter, its tables, and the numbers of the text.

The same substance has the same colour in each figure. The tables are read from data/P2/, and each number that the text
of the chapter gives is checked here with an `assert`.
"""

import math
import os
import random

import numpy as np

from chb.figlib import physics as pl

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter, one for each substance. Lines with these colours have a contrast of 3:1 or more on white.
IODINE = "#7A3E12"       # iodine molecules, brown
IODIDE = "#9A6FC4"       # iodide, violet
VITC = "#D9730D"         # vitamin C, orange
STARCH = "#1F2F7A"       # starch with iodine, dark blue
N2O5 = "#4C7391"         # dinitrogen pentoxide, grey-blue
NO2 = "#B3471B"          # nitrogen dioxide, red-brown
O2 = "#6D1A4D"           # oxygen, dark red
MARK = "#0F6868"         # a line or an area that is not a substance: a slope, a fit, a limit

R = 8.31446261815324e-3  # kJ/(mol K)
ZERO_C = 273.15


# ------------------------------------------------------------------------------- the gas of 1921 (daniels1921)
_run26 = pl.read_table(os.path.join(ROOT, "data", "P2", "daniels-johnston-1921", "extract", "run-26.csv"))
PI_26 = 331.3                                          # mmHg, all the N2O5 of run 26 (Table II)
_read = np.isfinite(_run26["t_min"])
T26 = _run26["t_min"][_read]                           # min
LEFT26 = PI_26 - _run26["p_mmHg"][_read]               # mmHg of N2O5 that is left
FIT26 = pl.linear_fit(T26, np.log(LEFT26))
K26 = -FIT26.slope                                     # 1/min
assert len(T26) == 16 and round(K26, 4) == 0.0900 and round(FIT26.slope_err, 4) == 0.0003


def left26(t):
    """The N2O5 that is left after t min in run 26 (mmHg), from the line through the logarithms."""
    return math.exp(FIT26(t))


def time26(left):
    """The time (min) at which run 26 has this much N2O5 (mmHg), between two readings, on a line in the logarithm."""
    return float(np.interp(-math.log(left), -np.log(LEFT26), T26))


_rates = pl.read_table(os.path.join(ROOT, "data", "P2", "daniels-johnston-1921", "extract", "rate-constants.csv"))
T_1921, K_1921, U_1921 = _rates["T_K"], _rates["k_per_s"], _rates["u_per_s"]
ARR = pl.linear_fit(1000 / T_1921, np.log(K_1921))     # equal weights, because the point at 0 °C has no error
EA = -ARR.slope * 1000 * R                             # kJ/mol
EA_ERR = ARR.slope_err * 1000 * R
assert round(EA, 1) == 103.1 and round(EA_ERR, 1) == 0.5
assert round(ARR.intercept, 1) == 31.3 and round(ARR.intercept_err, 1) == 0.2


# ------------------------------------------------------------------------------- the clock of 2019 (kerr2019)
KERR = pl.read_table(os.path.join(ROOT, "data", "P2", "kerr-2019", "extract", "switch-times.csv"))
KS = 0.57                                              # L/(mol s), the constant of the paper
C3, M3 = 0.003263, 0.0068718                           # mol/L, vitamin C and all iodine atoms of the third mixture
RATE3 = KS * M3 ** 2                                   # mol/(L s), iodine made in one second
TS3 = C3 / RATE3                                       # s, by the formula
assert round(TS3) == 121 and round(C3 / 119.60 * 1e5, 2) == 2.73


def nine():
    """The nine different mixtures of 2019, because one is in both parts of the table: m0, c0, mean, u."""
    keep = [i for i in range(len(KERR["part"])) if not (KERR["part"][i] == 2 and KERR["lugol_mL"][i] == 5)]
    return tuple(KERR[k][keep] for k in ("m0_mol_per_L", "c0_mol_per_L", "mean_s", "u_mean_s"))


def clock(c0, m0, ks=KS, ratio=1e4, end=300.0, dt=0.01, b0=0.0):
    """The clock with its two steps: iodine is made at the rate ks a^2 and taken away by vitamin C at the rate k1 b c,
    with k1 = ratio * ks. The method of Runge and Kutta, in mol/L and s. Gives t, iodide, iodine and vitamin C."""
    k1 = ratio * ks

    def f(b, c):
        fast = k1 * b * c
        return ks * (m0 - 2 * b) ** 2 - fast, -fast
    n = round(end / dt)
    out = np.empty((n + 1, 2))
    b, c = b0, c0
    out[0] = b, c
    for i in range(n):
        p = f(b, c)
        q = f(b + dt / 2 * p[0], c + dt / 2 * p[1])
        r = f(b + dt / 2 * q[0], c + dt / 2 * q[1])
        s = f(b + dt * r[0], c + dt * r[1])
        b += dt / 6 * (p[0] + 2 * q[0] + 2 * r[0] + s[0])
        c += dt / 6 * (p[1] + 2 * q[1] + 2 * r[1] + s[1])
        out[i + 1] = b, c
    return np.linspace(0, end, n + 1), m0 - 2 * out[:, 0], out[:, 0], out[:, 1]


# ------------------------------------------------------------------------------- the signs of the particles in the clock
def iodide(c, p, r=0.24, **kw):
    """One iodide ion: a small violet disc."""
    c.circle(p, r, color=IODIDE, width=0.5, fill=IODIDE, **kw)


def iodine(c, p, r=0.3, **kw):
    """One iodine molecule: two brown discs that touch."""
    for d in (-r, r):
        c.circle((p[0] + d, p[1]), r, color=IODINE, width=0.5, fill=IODINE, **kw)


def vitamin(c, p, r=0.42, used=False, **kw):
    """One molecule of vitamin C: an orange diamond, or only its edge when it has given its two hydrogen atoms."""
    x, y = p
    c.path([(x + r, y), (x, y + r), (x - r, y), (x, y - r)], closed=True, color=VITC, width=0.9,
           fill=None if used else VITC, **kw)


def cells(x0, y0, x1, y1, cols, rows, seed=1):
    """Places near the middles of the cells of a grid, in a mixed order, for signs in a box."""
    rnd = random.Random(seed)
    out = [(x0 + (x1 - x0) * (i + 0.32 + 0.36 * rnd.random()) / cols,
            y0 + (y1 - y0) * (j + 0.32 + 0.36 * rnd.random()) / rows) for j in range(rows) for i in range(cols)]
    rnd.shuffle(out)
    return out
