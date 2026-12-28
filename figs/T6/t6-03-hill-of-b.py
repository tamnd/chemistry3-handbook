"""T6, Chapter 3, fig:sel-hill-of-b. The levels of A, B and C in a tube or a batch, with the second step at a tenth of the speed of the first (the still picture of a moving one)."""

import math

from _t6 import A, B, GREY, curve, mark, page, plot, says, words
from _t6_03 import BEST, COAL, hillt

from chb.figlib import FULL, figure


@figure("t6-03-hill-of-b", size=(FULL, 3.1), kind="graph",
        alt="Three curves against the time in units of 1/k1 from 0 to 10. A falls from 1 to 0. B rises to 0.774 at 2.56 and falls "
            "slowly. C starts flat and rises to 0.59. A dotted line marks the top of B.")
def views(c):
    page(c, FULL, 3.1)
    at = plot(c, (1.4, 1.4, 11.2, 6.7), (0, 10), (0, 1), (0, 2, 4, 6, 8, 10), (0, 0.2, 0.4, 0.6, 0.8, 1), r"$k_1t$, the chances of the first step", "share")
    curve(c, at, lambda t: math.exp(-t), 0, 10, colour=A, width=2.0)
    curve(c, at, hillt, 0, 10, colour=B, width=2.6)
    curve(c, at, lambda t: 1 - math.exp(-t) - hillt(t), 0, 10, colour=COAL, width=2.0, dash="dashed")
    c.segment(at(BEST, 0), at(BEST, hillt(BEST)), color=GREY, width=1.0, dash="dotted")
    mark(c, *at(BEST, hillt(BEST)), B, r=0.1)
    words(c, *at(2.7, 0.87), "stop here: 0.774 at 2.56", pos="right", colour=B)
    words(c, 11.4, at(0, hillt(10))[1], "B", pos="right", colour=B)
    words(c, 11.4, at(0, 1 - hillt(10))[1], "C", pos="right", colour=COAL)
    words(c, *at(0.55, 0.72), "A", pos="right", colour=A)
    says(c, 13.2, 0.3, r"computed, $k_2/k_1 = 0.1$")
