"""F2, Chapter 8, fig:dis-shares. 100 dots in the water; equal volumes of a solvent with K = 3 take 75 of them, and then 75 percent of the rest."""

import random

from _f2_08 import WATER, tint
from _f2_08_funnel import OIL

from chb.figlib import FULL, figure

DOT = "#7A2A6B"
STATES = ((0, 100), (75, 25), (19, 6))
assert STATES[1][0] == 3 * STATES[1][1] and round(25 * 3 / 4) == STATES[2][0] and sum(STATES[2]) == 25


@figure("f2-08-shares-in-two-layers", size=(FULL, 2.5), panels=3, kind="particles",
        alt="Three boxes with a layer of solvent on a layer of water. In the first all 100 dots are in the water. In the second 75 are in the solvent and 25 in the water. "
            "In the third the solvent is fresh, and 19 are in the solvent and 6 in the water.")
def shares(*cs):
    rng = random.Random(75)
    for c, (up, low), name in zip(cs, STATES, ("before", "shaken once", "fresh solvent, shaken"), strict=True):
        c.view(-0.4, 12.4, -0.3, 10.4)
        c.caption = name
        for n, y, fill in ((low, 0, tint(WATER, 0.82)), (up, 5, OIL)):
            c.path([(0, y), (10, y), (10, y + 5), (0, y + 5)], closed=True, color=None, fill=fill)
            cells = [(i, j) for i in range(13) for j in range(8)]
            for i, j in rng.sample(cells, n):
                c.circle((0.55 + 0.74 * i + rng.uniform(-0.14, 0.14), y + 0.42 + 0.595 * j + rng.uniform(-0.1, 0.1)), 0.19, fill=DOT, color=DOT, width=0.2)
            c.text((10.1, y + 2.5), str(n), pos="right")
        c.segment((0, 5), (10, 5), color="muted", width=0.8)
        c.path([(0, 0), (10, 0), (10, 10), (0, 10)], closed=True, width=1.0)
