"""M1, Chapter 14: the chance of a cut against the length of the chain."""

import math

from _m1_14 import ONE, RADICAL, TWO, dot, graph, page, says, words

from chb.figlib import FULL, figure

H = 2.5


@figure("m1-14-long-ones-are-hit-first", size=(FULL, H), aspect="auto", kind="graph",
        alt="Three curves of the chance of at least one cut against the length from 0 to 8 mean chains. For 0.25 cuts per chain it rises "
             "slowly to 86 percent at 8. For 1 cut it is 63 percent at the mean chain and 98 percent at 4. For 3 cuts it is 95 percent at "
             "the mean chain.")
def hit(c):
    page(c, FULL, H)
    f = graph(c, (0, 8), (0, 1), (1.3, 1.25, 10.2, 5.3), (0, 1, 2, 4, 6, 8), (0, 0.25, 0.5, 0.75, 1), "length of the chain, mean chain = 1", "chance of at least one cut", yl=("0", "25 \\%", "50 \\%", "75 \\%", "100 \\%"))
    for q, ink, dash in ((0.25, ONE, "solid"), (1, TWO, "dashed"), (3, RADICAL, "dotted")):
        c.path([f(0.05 * k, 1 - math.exp(-q * 0.05 * k)) for k in range(161)], color=ink, width=1.8, dash=dash)
    for x in (1, 4):
        dot(c, f(x, 1 - math.exp(-0.25 * x)))
        words(c, *f(x + 0.12, 1 - math.exp(-0.25 * x) - 0.07), f"{100 * (1 - math.exp(-0.25 * x)):.0f} \\%", ONE, "right")
    for y, t, ink in ((4.75, "3 cuts per chain", RADICAL), (4.1, "1 cut per chain", TWO), (3.45, "1 cut for 4 chains", ONE)):
        words(c, 10.45, y, t, ink, "right")
    says(c, 13.2, 0.3, "computed")
