"""P7, Chapter 6, fig:ent-heat-with-current. The heat of a lead cell: a square against a straight line."""

from _p7 import page
from _p7_06 import CELLS, T, graph, say

from chb.figlib import FULL, MARK, figure

OHM = 0.010
TAKE = T * CELLS["lead"].slope / 1000
ZERO_AT = TAKE / OHM
assert (round(TAKE, 4), round(ZERO_AT, 1)) == (0.0617, 6.2)


@figure("p7-06-heat-with-current", size=(FULL, 3.0), kind="graph",
        alt="Heat in watts against the current from 0 to 12 amperes. The price of haste rises as a square to 1.44. The entropy part is a straight line that falls to -0.74. Their sum is "
            "a little below zero up to 6.2 amperes, and it reaches 0.70 at 12 amperes.")
def heat(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 12), (-0.8, 1.6), (1.6, 1.25, 12.6, 6.7), (0, 2, 4, 6, 8, 10, 12), (-0.8, -0.4, 0, 0.4, 0.8, 1.2, 1.6), "current, A", "heat given to the room, W",
              yl=["−0.8", "−0.4", "0", "0.4", "0.8", "1.2", "1.6"])
    c.segment(f(0, 0), f(12, 0), width=0.9)
    f.curve(lambda i: OHM * i * i, 0, 12, width=1.1, dash="dashed", color="ink")
    f.curve(lambda i: -TAKE * i, 0, 12, width=1.1, dash="dash dot", color="ink")
    f.curve(lambda i: OHM * i * i - TAKE * i, 0, 12, width=2.0, color="accent")
    c.circle(f(ZERO_AT, 0), 0.09, color="accent", fill="accent", layer=MARK)
    say(c, f(8.4, 0.95), "price of haste", pos="left", gap=0)
    say(c, f(6.4, -0.55), "entropy of the reaction", pos="left", gap=0)
    say(c, f(ZERO_AT, 0.14), "6.2 A", pos="center", gap=0, color="accent")
    say(c, f(10.4, 0.25), "both together", pos="right", gap=0, color="accent")
