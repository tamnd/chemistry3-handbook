"""P2, Chapter 6, fig:fas-fourteen-runs. The rate constants of the 14 runs of 1921 do not follow the start pressure."""

import math
import os

import numpy as np
from _p2_06 import MARK, N2O5, ROOT
from _p2_06_fit import HIGH, LOW, W

from chb.figlib import WIDE, figure
from chb.figlib import physics as pl

RUNS = pl.read_table(os.path.join(ROOT, "data", "P2", "daniels-johnston-1921", "extract", "table-2-averages.csv"))
T, P, K = RUNS["T_C"], RUNS["Pi_mmHg"], RUNS["k_e3_per_min"]
MEAN = {t: float(K[T == t].mean()) for t in (25, 35, 45, 55, 65)}
OFF = np.array([100 * (k / MEAN[t] - 1) for t, k in zip(T, K, strict=True)])                  # percent
assert len(K) == 14 and -7 < OFF.min() and OFF.max() < 12
assert round(100 * (8.83 / 7.54 - 1)) == 17 and round(100 * (8.83 - 7.54) / MEAN[35]) == 16


@figure("p2-06-fourteen-runs", size=(WIDE, 3.6), kind="graph",
        alt="Two graphs against the pressure of N2O5 at the start, from 33 to 696 millimetres of mercury. Above, the rate "
            "constants of 14 runs on a log axis lie on five level lines, one for each temperature from 25 to 65 degrees "
            "Celsius. A dashed line shows how the constant at 35 degrees would grow with order two. Below, each constant "
            "against the mean of its temperature: the runs differ by minus 7 to plus 12 percent.")
def fourteen_runs(c):
    xt, yt = range(0, 701, 100), (1, 10, 100)
    f = pl.Frame(c, (0, 750), (0, 2.8), box=(0, HIGH, W, 18.4))
    f.axes("", "k", yunit=r"10^{-3}\ \mathrm{min^{-1}}", xticks=xt, xticklabels=[""] * 8, yticks=[math.log10(v) for v in yt],
           yticklabels=[str(v) for v in yt], over=(0.8, 0.7))
    for t, m in MEAN.items():
        c.segment(f(0, math.log10(m)), f(735, math.log10(m)), color=MARK, width=1.0)
        c.label(f(735, math.log10(m)), rf"{t}\,^\circ\mathrm{{C}}", pos="right", color=MARK, gap=3)
    ps = np.linspace(45, 720, 80)
    c.curve(f.pts(ps, np.log10(7.54 * ps / 308.2)), color="muted", width=0.9, dash="dashed")
    c.text(f(395, 1.28), "order two at 35 °C", pos="right", color="muted", gap=0)
    c.points(f.pts(P, np.log10(K)), color=N2O5, r=2.4)
    g = pl.Frame(c, (0, 750), (-12, 15), box=(0, 0, W, LOW))
    g.axes("p_0", "", "mmHg", xticks=xt, yticks=(-10, 0, 10), over=(0.8, 0.5))
    c.segment(g(0, 0), g(750, 0), color=MARK, width=1.0)
    c.points(g.pts(P, OFF), color=N2O5, r=2.4)
    c.text(g(0, 15) + (0.1, 0.55), "above or below the mean (\\%)", pos="right", gap=4)
