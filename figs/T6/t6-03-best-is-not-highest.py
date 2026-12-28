"""T6, Chapter 3, fig:sel-best-is-not-highest. A that has reacted and B that is there, over the time in one tube. After the top the conversion goes on and B falls."""

import math

from _t6 import A, B, BACK, WRONG, curve, mark, page, plot, says, tint, words
from _t6_03 import BEST, hillt

from chb.figlib import FULL, figure


@figure("t6-03-best-is-not-highest", size=(FULL, 3.0), kind="graph",
        alt="Two curves over the time from 0 to 7. The conversion climbs to 1. B climbs to 0.774 at 2.56, where the conversion is "
            "0.92, and then falls. At a time of 4.6 the conversion is 0.99 and B is 0.690.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.4, 1.4, 9.6, 6.5), (0, 7), (0, 1), (0, 1, 2, 3, 4, 5, 6, 7), (0, 0.2, 0.4, 0.6, 0.8, 1), r"$k_1t$, the chances of the first step", "share")
    late = -math.log(0.01)
    c.path([at(BEST, 0), at(7, 0), at(7, 1), at(BEST, 1)], closed=True, color=None, width=0, fill=tint(WRONG, 0.93), layer=BACK)
    curve(c, at, lambda t: 1 - math.exp(-t), 0, 7, colour=A, width=2.2)
    curve(c, at, hillt, 0, 7, colour=B, width=2.6)
    for t in (BEST, late):
        mark(c, *at(t, 1 - math.exp(-t)), A, r=0.09)
        mark(c, *at(t, hillt(t)), B, r=0.09)
    words(c, *at(BEST + 0.1, 0.83), "0.92", pos="right", colour=A)
    words(c, *at(BEST, 0.68), "0.774", colour=B)
    words(c, *at(late, 0.9), "0.99", colour=A)
    words(c, *at(late, 0.59), "0.690", colour=B)
    words(c, *at(4.9, 0.25), ["after the top:", "more used, less made"], colour=WRONG)
    words(c, 9.9, at(0, 0.98)[1], ["A that has reacted"], pos="right", colour=A)
    words(c, 9.9, at(0, hillt(7))[1], "B that is there", pos="right", colour=B)
    says(c, 13.2, 0.3, r"computed, $k_2/k_1 = 0.1$")
