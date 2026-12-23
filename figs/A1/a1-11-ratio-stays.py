"""A1, Chapter 11, fig:cal-ratio-stays. Ten runs of one sample with a different loss in each. Simulated."""

import numpy as np
from _a1_11 import ANALYTE, INDICATOR, RIGHT, STRUT, dots, page, plot

from chb.figlib import FULL, figure

RNG = np.random.default_rng(47)
KEPT = 1 - RNG.uniform(0.0, 0.25, 10)
ONE, TWO = KEPT * (1 + RNG.normal(0, 0.0045, 10)), KEPT * (1 + RNG.normal(0, 0.0045, 10))
RATIO = ONE / TWO
P1, P2, PR = (100 * v / v.mean() for v in (ONE, TWO, RATIO))
assert 0.55 <= PR.std(ddof=1) < 0.65 and P1.std(ddof=1) > 6


@figure("a1-11-ratio-stays", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Two plots with one scale, in percent of the mean of ten runs. Left: the two signals jump between about 85 and 115 percent, and they jump together. Right: their ratio stays at 100 percent in all ten runs.")
def ratio(c):
    page(c, FULL, 2.3)
    runs = range(1, 11)
    f = plot(c, (1.0, 1.2, 6.4, 4.85), (0, 10.8), (80, 120), (1, 4, 7, 10), (80, 90, 100, 110, 120), "run", "percent of the mean")
    f.curve((list(runs), list(P1)), color=ANALYTE, width=1.0)
    dots(f, runs, P1, ANALYTE, 0.1)
    dots(f, runs, P2, INDICATOR, 0.13, hollow=True)
    c.text((6.4, 5.27), STRUT + "two signals", pos="left", color=ANALYTE)
    g = plot(c, (7.8, 1.2, 13.1, 4.85), (0, 10.8), (80, 120), (1, 4, 7, 10), (80, 90, 100, 110, 120), "run", "")
    g.curve((list(runs), list(PR)), color=RIGHT, width=1.0)
    dots(g, runs, PR, RIGHT, 0.1)
    c.text((13.1, 5.27), STRUT + "their ratio", pos="left", color=RIGHT)
