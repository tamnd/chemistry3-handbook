"""A1, Chapter 14, fig:qua-370. 370 days of a method without a fault, drawn by lot, and the one day that rings."""

import numpy as np
from _a1_14 import ANALYTE, Chart, LIMIT, page, words

from chb.figlib import FULL, figure

DAY, SEED = 283, 0


def lot():
    """The first lot of 370 normal values in which exactly one lies outside three standard deviations, on the day DAY, and no other comes near the lines."""
    for seed in range(200000):
        v = np.random.default_rng(seed).normal(size=370)
        if [int(k) + 1 for k in np.flatnonzero(abs(v) > 2.8)] == [DAY] and abs(v[DAY - 1]) > 3.2:
            return v
    raise ValueError("no such lot")


VALUES = lot()


@figure("a1-14-false-alarm-count", size=(FULL, 2.2), aspect="auto", kind="graph",
        alt="A chart with 370 small points for 370 working days. All of them lie between the two limits except one, on day 283, which has a ring.")
def count(c):
    page(c, FULL, 2.2)
    g = Chart(c, (0.95, 0.95, 13.2, 5.35), 370, warn=False)
    g.points(VALUES, r=0.042, join=False)
    for day in (1, 100, 200, 300, 370):
        c.segment((g.x(day), 0.95), (g.x(day), 0.85), color="ink", width=0.6)
        words(c, (g.x(day), 0.6), str(day))
    words(c, (0.85, g.y(3)), "$+3s$", pos="left", colour=LIMIT)
    words(c, (0.85, g.y(-3)), "$-3s$", pos="left", colour=LIMIT)
    y = g.y(VALUES[DAY - 1])
    words(c, (g.x(DAY) - 0.25, y - 0.12), "nothing was wrong on this day", pos="left", colour=LIMIT)
    words(c, (13.2, 0.18), "working day", pos="left", colour="mutedtext")
