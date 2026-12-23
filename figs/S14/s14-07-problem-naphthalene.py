"""S14, Chapter 7, fig:rng-problem-naphthalene. The frame of naphthalene with single lines only."""

import math

from _s14 import page
from _s14_07 import net

from chb.figlib import WIDE, figure


@figure("s14-07-problem-naphthalene", size=(WIDE, 1.15), kind="structure",
        alt="Two rings of six that share one side. All eleven lines are single, and there are no letters.")
def frame(c):
    page(c, WIDE, 1.15)
    r = 1.1
    points, sides = net(c, (5.4 - r * math.sqrt(3) / 2, 1.46), ((0, 0), (1, 0)), r=r, width=1.4)
    assert (len(points), len(sides)) == (10, 11)
