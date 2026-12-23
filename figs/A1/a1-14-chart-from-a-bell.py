"""A1, Chapter 14, fig:qua-bell. The bell of the normal distribution, turned on its side, beside the points of a chart that were drawn by lot from it."""

import numpy as np
from _a1_14 import ANALYTE, Chart, LIMIT, bell, page, tint, words

from chb.figlib import FULL, figure

VALUES = np.random.default_rng(21).normal(size=40)
assert abs(VALUES).max() < 3


@figure("a1-14-chart-from-a-bell", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Left, forty points between two limits, most of them near the middle line. Right, at the same heights, a bell on its side. The part between the dotted lines is 95.4 percent, and between the limits 99.7 "
            "percent.")
def side(c):
    page(c, FULL, 2.4)
    g = Chart(c, (0.2, 0.7, 7.6, 5.85), 40)
    g.points(VALUES, join=False, r=0.08)
    x0, k = 8.1, 7.0
    zs = [-4 + 8 * i / 160 for i in range(161)]
    for lo, hi, ink, f in ((-3, 3, ANALYTE, 0.88), (-2, 2, ANALYTE, 0.7)):
        part = [z for z in zs if lo <= z <= hi]
        c.polygon([(x0, g.y(lo))] + [(x0 + k * bell(z), g.y(z)) for z in part] + [(x0, g.y(hi))], fill=tint(ink, f), color=None)
    c.path([(x0 + k * bell(z), g.y(z)) for z in zs], color=ANALYTE, width=1.8)
    c.segment((x0, g.y(-4)), (x0, g.y(4)), color="ink", width=0.7)
    for z in (-3, -2, 0, 2, 3):
        c.segment((7.6, g.y(z)), (11.1 if z else x0 + k * bell(0), g.y(z)), color=LIMIT if abs(z) == 3 else "muted", width=0.9 if abs(z) == 3 else 0.6, dash="dotted" if abs(z) == 2 else "solid")
    c.brace((11.2, g.y(2)), (11.2, g.y(-2)), color="muted")
    words(c, (11.45, g.y(0)), "95.4 \\%", pos="right")
    words(c, (11.25, g.y(3)), "$\\bar x + 3s$", pos="right", colour=LIMIT)
    words(c, (11.25, g.y(-3)), "$\\bar x - 3s$", pos="right", colour=LIMIT)
    words(c, (3.9, 0.35), "forty days", colour="mutedtext")
    words(c, (9.6, 0.35), "how often a value comes", colour="mutedtext")
