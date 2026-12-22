"""P2, Chapter 8, fig:pro-misconception-stomach. The acid inside you beside those on the table and under the sink."""

import math

from _p2_08 import ACID, BASE

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

SINK = 14 + math.log10(1.0)                            # sodium hydroxide with 1 mol/L, all split
# dressman1990: a median; fda2007: ranges
THINGS = (("your stomach before a meal", 1.7, 1.7), ("lemon juice", 2.0, 2.6), ("vinegar", 2.4, 3.4),
          ("orange juice", 3.30, 4.19), ("sodium hydroxide, 1 mol/L", SINK, SINK))


@figure("p2-08-misconception-stomach", size=(FULL, 1.75), kind="graph", aspect="auto",
        alt="Five things on a scale of pH from 0 to 14. The stomach before a meal is at 1.7, further to the acid side than "
            "lemon juice from 2.0 to 2.6, vinegar from 2.4 to 3.4 and orange juice from 3.3 to 4.2. At the other end, at 14, "
            "is sodium hydroxide with one mole in a litre.")
def misconception_stomach(c):
    n = len(THINGS)
    pl.plot_frame(c, 0, 14, 0, n, x="\\mathrm{pH}", xticks=range(0, 15), yticks=(), y="")
    c.segment((7, 0), (7, n), color="ink", width=0.8, dash="dashed")
    for k, (name, lo, hi) in enumerate(THINGS):
        y, colour = n - k - 0.5, ACID if hi < 7 else BASE
        if hi > lo:
            c.segment((lo, y), (hi, y), color=colour, width=3.6)
        else:
            c.point((lo, y), color=colour, r=2.8)
        c.text((0, y), name, pos="left", tick=True, gap=6)
