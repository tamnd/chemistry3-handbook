"""S14, Chapter 6, fig:shp-what-counts-as-one-group. A single, a double and a triple bond and a lone pair, each one group."""

import numpy as np
from _s14 import LONE, page
from _s14_06 import band, flat

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s14-06-what-counts-as-one-group", size=(FULL, 1.55), kind="structure",
        alt="Four small Lewis structures, each with one pale band. In methane the band lies on one single bond, 2 electrons. In "
            "methanal it lies on the double bond, 4 electrons. In hydrogen cyanide it lies on the triple bond, 6 electrons. In ammonia "
            "it lies on the lone pair at N, 2 electrons.")
def one_group(c):
    page(c, FULL, 1.55)
    y, b = 2.35, 0.98
    x = [1.7, 5.05, 8.5, 11.85]
    band(c, (x[0], y), (x[0] + b, y))
    flat(c, (x[0], y), [("C", 0, 0), ("H", 1, 0), ("H", 0, 1), ("H", -1, 0), ("H", 0, -1)], [(0, k, 1) for k in range(1, 5)], bond=b)
    band(c, (x[1], y), (x[1], y + b), r=0.24)
    flat(c, (x[1], y), [("C", 0, 0), ("O", 0, 1), ("H", -0.87, -0.5), ("H", 0.87, -0.5)], [(0, 1, 2), (0, 2, 1), (0, 3, 1)],
         [(1, 30), (1, 150)], bond=b)
    band(c, (x[2], y), (x[2] + b, y), r=0.27)
    flat(c, (x[2], y), [("C", 0, 0), ("N", 1, 0), ("H", -1, 0)], [(0, 1, 3), (0, 2, 1)], [(1, 0)], bond=b)
    band(c, (x[3], y + 0.02), (x[3], y + 0.4), r=0.24, colour=LONE)
    flat(c, (x[3], y), [("N", 0, 0), ("H", -1, 0), ("H", 1, 0), ("H", 0, -1)], [(0, k, 1) for k in (1, 2, 3)], [(0, 90)], bond=b)
    for u, name, n in zip(x, ("a single bond", "a double bond", "a triple bond", "a lone pair"), (2, 4, 6, 2), strict=True):
        c.text((u, 0.72), name, size="small")
        c.text((u, 0.3), f"one group, {n} electrons", size="footnotesize", color="mutedtext")
    for u in np.convolve(x, [0.5, 0.5], "valid"):
        c.segment((u, 0.3), (u, 3.7), color="light", width=0.8)
