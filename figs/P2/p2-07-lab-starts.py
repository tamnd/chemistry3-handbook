"""P2, Chapter 7, fig:cat-lab-starts. The data lab, first way: the rates at the start of the runs of 1913, and the line of the law.

p/t of each sample up to 80 percent split, with a least-squares line in t; its value at t = 0 is the rate at the start."""

import numpy as np
from _p2_07 import K_FRU, K_GLU, RED, SUGARS, YEAST, runs

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

DATA = runs(pl.read_table("data/P2/michaelis-menten-1913/extract/time-courses.csv"))
MEAN = {n: [(t, p / t) for t, p in zip(*DATA[n], strict=True) if p < 0.8 * float(n)] for n in SUGARS}


def line(x, y):
    """Least squares y = u + v x: (u, v) and their covariance."""
    m = np.column_stack([np.ones(len(x)), x])
    b = np.linalg.lstsq(m, y, rcond=None)[0]
    left = np.asarray(y) - m @ b
    return b, np.linalg.inv(m.T @ m) * (left @ left) / (len(x) - 2)


FIT = {n: line(*map(np.array, zip(*MEAN[n], strict=True))) for n in SUGARS}
START = np.array([FIT[n][0][0] for n in SUGARS])
assert [round(float(r), 2) for r in START] == [0.45, 0.52, 0.68, 0.69, 0.75], START
assert all(0.0095 < np.sqrt(FIT[n][1][0, 0]) < 0.04 for n in SUGARS)
A = np.array([float(n) for n in SUGARS])
(U, V), COV = line(A, A / START)
RM, KM_FIT = 1 / V, U / V
SLOPES = np.array([1 / V, -U / V ** 2])
assert (round(RM, 2), round(np.sqrt(COV[1, 1]) / V ** 2, 2)) == (0.79, 0.01)
assert (round(KM_FIT), round(float(np.sqrt(SLOPES @ COV @ SLOPES)))) == (18, 3)
assert round(1 / K_FRU + 1 / K_GLU, 4) == 0.0280


@figure("p2-07-lab-starts", size=(FULL, 3.1), kind="graph",
        alt="Two graphs. (a) The average rate up to each sample against the time, for five runs. Each run lies near a line that "
            "falls with the time. The lines meet the axis at 0.45, 0.52, 0.68, 0.69 and 0.75. (b) The sugar at the start divided "
            "by the rate at the start, against the sugar: five points near a rising line. Below, the distances from the line, "
            "between minus 6 and plus 5 minutes.")
def lab_starts(c):
    left = pl.Frame(c, (0, 160), (0, 0.85), box=(0, 0, 2.65, 2.75))
    left.axes("t", "p/t", "min", "mmol/(L\\,min)", xticks=(0, 50, 100, 150), yticks=(0, 0.2, 0.4, 0.6, 0.8), over=0.18)
    ends = {"20.8": 78, "41.6": 108, "83": 152, "166.7": 122, "333": 122}
    lift = {"166.7": 0.022, "333": -0.022}
    for i, n in enumerate(SUGARS):
        (u, v), _ = FIT[n]
        dash = "solid" if i % 2 == 0 else "dashed"
        c.segment(left(0, u), left(ends[n], u + v * ends[n]), color=YEAST, width=1.0, dash=dash)
        for t, y in MEAN[n]:
            c.point(left(t, y), color=RED if i % 2 == 0 else "ink", hollow=i % 2 == 0, r=2.0)
        c.text(left(ends[n], u + v * ends[n] + lift.get(n, 0)), n, pos="right", gap=3)
    c.text((1.3, -0.62), "(a) the starts")
    top = pl.Frame(c, (0, 350), (0, 500), box=(3.85, 1.2, 6.3, 2.75))
    low = pl.Frame(c, (0, 350), (-10, 10), box=(3.85, 0, 6.3, 0.7))
    top.axes("", "a/r_0", "", "min", xticks=(0, 100, 200, 300), yticks=(0, 200, 400), xticklabels=("", "", "", ""), over=0.18)
    low.axes("a", r"\mathrm{point} - \mathrm{line}", "mmol/L", "", xticks=(0, 100, 200, 300), yticks=(-5, 0, 5), over=0.18)
    c.segment(top(0, U), top(350, U + 350 * V), color=YEAST, width=1.2)
    c.segment(low(0, 0), low(350, 0), color=YEAST, width=1.0)
    for x, r in zip(A, START, strict=True):
        c.point(top(x, x / r), color=RED, r=2.2)
        c.point(low(x, x / r - U - V * x), color=RED, r=2.2)
    c.text((5.0, -0.62), "(b) the line of the law")
