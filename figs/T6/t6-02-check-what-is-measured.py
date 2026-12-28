"""T6, Chapter 2, fig:rfd-check-what-is-measured. Four small experiments, and what somebody wrote down in each. The answer is not in the picture."""

import math

from _t6 import GREY, page, plot, ring, scatter, words
from _t6_02 import card
from _vessels import batch, tank, tube

from chb.figlib import FULL, figure


@figure("t6-02-check-what-is-measured", size=(FULL, 3.0), kind="apparatus",
        alt="Four cards. In (a) a pot, and nine dots over time. In (b) a stirred tank with a dot for the inlet and a dot for the "
            "outlet, far apart. In (c) a long tube with a dot for the inlet and one near zero for the outlet. In (d) a short bed of "
            "grains with two dots at nearly the same height.")
def views(c):
    page(c, FULL, 3.0)
    xs = [1.75, 5.07, 8.39, 11.71]
    for x, t in zip(xs, "abcd", strict=True):
        card(c, x - 1.55, 0.3, x + 1.55, 7.3, f"({t})")
    batch(c, xs[0], 4.5, w=1.2, h=1.3, left=0.6)
    tank(c, xs[1], 4.5, w=1.45, h=1.3, reach=0.35)
    tube(c, xs[2] - 1.0, 5.3, length=2.0, h=0.5, reach=0.25, left=lambda s: math.exp(-2.3 * s))
    tube(c, xs[3] - 0.3, 5.3, length=0.6, h=0.7, reach=0.5, left=lambda s: 1 - 0.05 * s)
    for p in scatter(15, xs[3] - 0.3, 4.97, xs[3] + 0.3, 5.63, r=0.05, seed=5):
        c.circle(p, 0.05, fill=GREY, color=GREY, width=0.5)
    for i, x in enumerate(xs):
        at = plot(c, (x - 1.05, 1.4, x + 0.95, 3.4), (0, 1), (0, 1.1), (), (), "time" if i == 0 else "", "c of A")
        if i == 0:
            for k in range(9):
                ring(c, *at(0.02 + 0.115 * k, math.exp(-2.0 * k / 8)), r=0.075)
        else:
            for u, v, t in ((0.25, 1.0, "in"), (0.75, (0.4, 0.1, 0.95)[i - 1], "out")):
                ring(c, *at(u, v), r=0.09)
                words(c, at(u, 0)[0], 1.08, t, colour="mutedtext")
