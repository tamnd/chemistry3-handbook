"""T6, Chapter 3, fig:sel-orders-cross. The rates of a first-order and a second-order reaction against the level of A, and the place where they are equal."""

from _t6 import A, B, BACK, curve, mark, page, plot, says, tint, words
from _t6_03 import COAL, RATIO, same

from chb.figlib import FULL, figure


@figure("t6-03-orders-cross", size=(FULL, 2.9), kind="graph",
        alt="A graph of two rates against the level of A from 0 to 1. The rate of B is a straight line to 1. The rate of C is a "
            "parabola to 4. They cross at a quarter of the feed. Left of the crossing B is faster, right of it C.")
def views(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.5, 1.4, 9.6, 6.2), (0, 1), (0, 4), (0, 0.25, 0.5, 0.75, 1), (0, 1, 2, 3, 4), "level of A, as a share of the feed", r"rate, in units of $k_1c_0$")
    c.path([at(0, 0), at(0.25, 0), at(0.25, 4), at(0, 4)], closed=True, color=None, width=0, fill=tint(B, 0.86), layer=BACK)
    curve(c, at, lambda s: s, 0, 1, colour=B, width=2.4)
    curve(c, at, lambda s: RATIO * s * s, 0, 1, colour=COAL, width=2.4)
    same(1 / RATIO, 0.25, 9)
    mark(c, *at(0.25, 0.25), "ink", r=0.1)
    words(c, *at(0.125, 3.4), ["B", "wins"], colour=B)
    words(c, *at(0.42, 3.4), ["C wins"], colour=COAL)
    words(c, 9.8, at(1, 1)[1], "B, first order", pos="right", colour=B)
    words(c, 9.8, at(1, 3.9)[1], "C, second order", pos="right", colour=COAL)
    says(c, 13.2, 0.3, "computed, invented constants")
