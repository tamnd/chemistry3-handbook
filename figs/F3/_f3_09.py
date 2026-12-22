"""Shared by the figures of F3, Chapter 9: the colours of the chapter, its data sets, the fit of a line, and drawing helpers.

The data sets are those of data/P2/kerr-2019 (the clock of vitamin C), data/F3/tn1900-so2 (sulfur dioxide in nitrogen),
data/P2/bates-bower-1954 (the silver electrode) and the four sets of Anscombe (1973), typed here from the page of the
NIST/SEMATECH e-Handbook of Statistical Methods. Each number that the text gives for them is checked here with an
`assert`. `fit` uses the sums of the text with exact fractions, and `again` finds the same line a second way, with the
solver of numpy, so the two do not share a formula.
"""

import csv
import math
import os
from fractions import Fraction
from types import SimpleNamespace

import numpy as np

from chb.figlib import physics as ph
from chb.figlib import tint

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
READ = "#4C7391"         # a point, grey-blue
LINE = "#B3471B"         # the best line, red-brown
REST = "#5B3E8C"         # a residual and its square, violet


def rows(*path):
    with open(os.path.join(ROOT, "data", *path), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith("#")))


def fit(xs, ys):
    """The best line by the sums of the text, in exact fractions, and the uncertainties of its slope and constant."""
    x, y = [Fraction(str(v)) for v in xs], [Fraction(str(v)) for v in ys]
    n = len(x)
    xm, ym = sum(x) / n, sum(y) / n
    sxx, sxy = sum((a - xm) ** 2 for a in x), sum((a - xm) * b for a, b in zip(x, y, strict=True))
    b = sxy / sxx
    a = ym - b * xm
    d = [q - a - b * p for p, q in zip(x, y, strict=True)]
    rest, total = sum(e * e for e in d), sum((q - ym) ** 2 for q in y)
    u = math.sqrt(rest / (n - 2))
    f = SimpleNamespace(n=n, x=[float(v) for v in x], y=[float(v) for v in y], xm=float(xm), ym=float(ym), sxx=float(sxx),
                        sxy=float(sxy), total=float(total), rest=float(rest), a=float(a), b=float(b), u=u,
                        ub=u / math.sqrt(sxx), ua=u * math.sqrt(1 / n + xm * xm / sxx), d=[float(e) for e in d],
                        r2=float(1 - rest / total))
    f.at = lambda v: f.a + f.b * v
    again(f)
    return f


def again(f):
    """The second way: the solver of numpy, and the inverse of its matrix for the uncertainties."""
    m = np.c_[np.ones(f.n), f.x]
    p, *_ = np.linalg.lstsq(m, np.array(f.y), rcond=None)
    rest = np.array(f.y) - m @ p
    cov = np.linalg.inv(m.T @ m) * (rest @ rest) / (f.n - 2)
    for mine, other in ((f.a, p[0]), (f.b, p[1]), (f.ua, math.sqrt(cov[0, 0])), (f.ub, math.sqrt(cov[1, 1])),
                        (f.r2, np.corrcoef(f.x, f.y)[0, 1] ** 2)):
        assert abs(mine - other) <= 1e-6 * max(abs(mine), 1e-3), (mine, other)


def wfit(xs, ys, us):
    """The best line when the points have unequal uncertainties: each square is divided by the square of its own u."""
    w = [1 / u ** 2 for u in us]
    whole = sum(w)
    xm, ym = (sum(p * v for p, v in zip(w, vs, strict=True)) / whole for vs in (xs, ys))
    sxx = sum(p * (x - xm) ** 2 for p, x in zip(w, xs, strict=True))
    b = sum(p * (x - xm) * y for p, x, y in zip(w, xs, ys, strict=True)) / sxx
    f = SimpleNamespace(xm=xm, ym=ym, b=b, a=ym - b * xm, ub=1 / math.sqrt(sxx), ua=math.sqrt(1 / whole + xm * xm / sxx))
    q = np.polyfit(xs, ys, 1, w=[1 / u for u in us])                  # the second way
    assert abs(q[0] - f.b) < 1e-8 * abs(f.b) + 1e-9 and abs(q[1] - f.a) < 1e-6
    return f


def near(value, printed, digits):
    """True if the value rounds to the printed number with so many digits after the point."""
    return abs(value - printed) <= 0.5000001 * 10.0 ** -digits


def square_sum(xs, ys, a, b):
    return sum((q - a - b * p) ** 2 for p, q in zip(xs, ys, strict=True))


# ------------------------------------------------------------------------------- the clock of vitamin C, by hand
_clock = [r for r in rows("P2", "kerr-2019", "extract", "switch-times.csv") if r["part"] == "1"]
MG = [5000 / int(r["water_mL"]) for r in _clock]         # 5 mL of 1 tablet of 1000 mg in this volume of water
TIMES = [(float(r["t1_s"]), float(r["t2_s"])) for r in _clock]
MEANS = [sum(t) / 2 for t in TIMES]
HAND_X, HAND_Y = [round(v) for v in MG], [math.floor(v + 0.5) for v in MEANS]
assert HAND_X == [42, 56, 83, 111, 167] and HAND_Y == [46, 72, 120, 161, 227]
HAND = fit(HAND_X, HAND_Y)
assert near(HAND.xm, 91.8, 9) and near(HAND.ym, 125.2, 9) and near(HAND.sxx, 9862.8, 9) and near(HAND.sxy, 14237.2, 9)
assert near(HAND.b, 1.4435, 4) and near(HAND.a, -7.3, 1) and near(HAND.rest, 223.0, 1) and near(HAND.total, 20774.8, 9)
assert [round(v, 1) for v in HAND.d] == [-7.3, -1.5, 7.5, 8.1, -6.8] and near(HAND.u, 8.6, 1) and near(HAND.r2, 0.9893, 4)
assert near(HAND.ub, 0.087, 3) and near(HAND.ua, 8.9, 1)
# The two other candidates of the text: through the first and the last point, and 1.4 s for each milligram.
ENDS_B = (227 - 46) / (167 - 42)
ENDS_A = 46 - ENDS_B * 42
assert near(ENDS_B, 1.448, 3) and near(ENDS_A, -14.8, 1) and near(square_sum(HAND_X, HAND_Y, ENDS_A, ENDS_B), 474.6, 1)
assert near(square_sum(HAND_X, HAND_Y, 0, 1.4), 296.8, 1)
# With the numbers of the table, not rounded: the five means, and all ten readings.
CLOCK = fit(MG, MEANS)
assert near(CLOCK.b, 1.448, 3) and near(CLOCK.ub, 0.079, 3) and near(CLOCK.a, -7.7, 1) and near(CLOCK.ua, 8.1, 1)
assert near(CLOCK.u, 7.9, 1) and near(CLOCK.r2, 0.991, 3)
# If the scatter of a time is 5 percent of the time, the short times get more weight.
SHARE = wfit(HAND_X, HAND_Y, [0.05 * v for v in HAND_Y])
assert near(SHARE.b, 1.57, 2) and near(SHARE.ub, 0.07, 2) and near(SHARE.a, -18.2, 1) and near(SHARE.ua, 4.3, 1)
TEN = fit([x for x in MG for _ in range(2)], [t for pair in TIMES for t in pair])
assert near(TEN.b, CLOCK.b, 6) and near(TEN.a, CLOCK.a, 5) and near(TEN.ub, 0.082, 3)

# ------------------------------------------------------------------------------------------ sulfur dioxide
_std = rows("F3", "tn1900-so2", "extract", "standards.csv")
_rat = rows("F3", "tn1900-so2", "extract", "ratios.csv")
FRACTION = {r["standard"]: float(r["fraction_umol_per_mol"]) for r in _std}
RUNS = {k: [float(r["ratio"]) for r in _rat if r["standard"] == k] for k in FRACTION}
CYLINDER = [float(r["ratio"]) for r in rows("F3", "tn1900-so2", "extract", "cylinder-c05.csv")]
ORDER = sorted(FRACTION, key=FRACTION.get)
assert ORDER == ["S117", "S097", "S113", "S119", "S101"] and all(len(v) == 10 for v in RUNS.values())
RATIO = {k: sum(v) / 10 for k, v in RUNS.items()}
assert [round(RATIO[k], 4) for k in ORDER] == [0.7965, 0.8953, 1.0047, 1.1045, 1.2060]
SO2 = fit([FRACTION[k] for k in ORDER], [repr(RATIO[k]) for k in ORDER])
assert near(SO2.b, 0.020165, 6) and near(SO2.ub, 0.000044, 6) and near(SO2.a, -0.0068, 4) and near(SO2.ua, 0.0022, 4)
assert near(SO2.xm, 49.998, 3) and near(SO2.sxx, 260.1, 1) and near(SO2.r2, 0.999985, 6) and near(SO2.u, 0.00072, 5)
assert [round(1e4 * e, 1) for e in SO2.d] == [-4.8, 10.1, -5.1, -1.6, 1.4]
CYL = sum(CYLINDER) / 21
CYL_S = math.sqrt(sum((v - CYL) ** 2 for v in CYLINDER) / 20)
assert len(CYLINDER) == 21 and near(CYL, 0.991793, 6) and near(CYL_S, 0.0015, 4) and near((CYL - SO2.a) / SO2.b, 49.52, 2)

# ------------------------------------------------------------------------------------------ the silver electrode
_volt = rows("P2", "bates-bower-1954", "extract", "table-1.csv")
VOLT_T, VOLT_E = [float(r["t_C"]) for r in _volt], [float(r["E0_V"]) for r in _volt]
VOLT = fit(VOLT_T, VOLT_E)
assert VOLT.n == 17 and near(VOLT.r2, 0.992, 3) and near(1000 * VOLT.b, -0.758, 3) and near(VOLT.a, 0.2403, 4)

# ------------------------------------------------------------------------------------------ the four sets of Anscombe
_x = [10, 8, 13, 9, 11, 14, 6, 4, 12, 7, 5]
ANSCOMBE = [
    (_x, [8.04, 6.95, 7.58, 8.81, 8.33, 9.96, 7.24, 4.26, 10.84, 4.82, 5.68]),
    (_x, [9.14, 8.14, 8.74, 8.77, 9.26, 8.10, 6.13, 3.10, 9.13, 7.26, 4.74]),
    (_x, [7.46, 6.77, 12.74, 7.11, 7.81, 8.84, 6.08, 5.39, 8.15, 6.42, 5.73]),
    ([8] * 7 + [19] + [8] * 3, [6.58, 5.76, 7.71, 8.84, 8.47, 7.04, 5.25, 12.50, 5.56, 7.91, 6.89]),
]
FOUR = [fit(p, q) for p, q in ANSCOMBE]
for _f in FOUR:
    assert _f.xm == 9 and near(_f.ym, 7.50, 2) and _f.sxx == 110 and near(_f.a, 3.00, 2) and near(_f.b, 0.500, 3)
    assert near(_f.u, 1.24, 2) and near(_f.ub, 0.118, 3) and near(_f.r2, 0.67, 2)


def frame(c, xr, yr, box, **kw):
    f = ph.Frame(c, xr, yr, box=box)
    f.axes(**kw)
    return f


def straight(f, a, b, x0, x1, color=LINE, width=1.1, dash="solid"):
    f.c.segment(f(x0, a + b * x0), f(x1, a + b * x1), color=color, width=width, dash=dash)


def drops(f, xs, ys, a, b, color=REST, width=1.0):
    """The vertical distances of the points from the line y = a + b x."""
    for x, y in zip(xs, ys, strict=True):
        f.c.segment(f(x, a + b * x), f(x, y), color=color, width=width)


def dots(f, xs, ys, color=READ, r=2.4, **kw):
    for x, y in zip(xs, ys, strict=True):
        f.point(x, y, color=color, r=r, **kw)


__all__ = ["ANSCOMBE", "CLOCK", "CYL", "CYLINDER", "CYL_S", "ENDS_A", "ENDS_B", "FOUR", "FRACTION", "HAND", "HAND_X", "HAND_Y",
           "LINE", "MEANS", "MG", "ORDER", "RATIO", "READ", "REST", "RUNS", "SHARE", "SO2", "TEN", "TIMES", "VOLT", "VOLT_E",
           "VOLT_T", "dots", "drops", "fit", "frame", "near", "square_sum", "straight", "tint", "wfit"]
