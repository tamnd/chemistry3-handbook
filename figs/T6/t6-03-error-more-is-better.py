"""T6, Chapter 3, fig:sel-error-more-is-better. The wrong idea that B grows with the conversion, and what a tube does when B can react further."""

import math

from _t6 import A, B, WRONG, cross, mark, page, plot, says, words
from _t6_03 import BEST, hillx

from chb.figlib import FULL, figure


@figure("t6-03-error-more-is-better", size=(FULL, 2.9), kind="graph",
        alt="A graph of B against the conversion of A. A dashed red line goes straight up to 1 and carries a cross. A full line "
            "rises beside it, reaches 0.774 at 92 percent and falls steeply to 0 at the end. A point marks 0.690 at 99 percent.")
def views(c):
    page(c, FULL, 2.9)
    at = plot(c, (1.4, 1.4, 9.4, 6.3), (0, 1), (0, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.2, 0.4, 0.6, 0.8, 1), "conversion of A", "B, as a share of the feed")
    c.segment(at(0, 0), at(1, 1), color=WRONG, width=1.8, dash="dashed")
    us = [1 - 10 ** (-0.03 * i) for i in range(400)] + [1]
    c.path([at(u, hillx(u)) for u in us], color=B, width=2.6)
    bx = 1 - math.exp(-BEST)
    mark(c, *at(bx, hillx(bx)), B, r=0.1)
    mark(c, *at(0.99, hillx(0.99)), B, r=0.1)
    cross(c, *at(0.55, 0.68), r=0.2)
    words(c, *at(0.12, 0.68), "more used, more made", pos="right", colour=WRONG)
    words(c, *at(0.84, 0.6), "0.774", colour=B)
    words(c, 9.75, at(0, 0.69)[1], ["0.690", "at 99 percent"], pos="right", colour=B)
    words(c, 9.75, at(0, 0.2)[1], ["all A used,", "no B left"], pos="right", colour=B)
    says(c, 13.2, 0.3, r"computed, $k_2/k_1 = 0.1$")
