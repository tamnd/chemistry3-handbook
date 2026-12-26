"""M1, Chapter 5, fig:flr-problem-find-p. The share of the chains of one sample on a scale of factors of ten."""

import math

from _m1_05 import ONE, graph, num, page

from chb.figlib import FULL, figure


@figure("m1-05-problem-find-p", size=(FULL, 2.9), kind="graph",
        alt="The share of the chains from 0.01 to 10 percent, in factors of ten, against the length from 0 to 140 units. A straight line falls from 4 percent at one unit through 0.4 percent at about 57 units to 0.04 percent at about 114 units.")
def line(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 140), (-2, 1), (1.5, 1.25, 12.6, 6.45), range(0, 141, 10), range(-2, 2), "length, units", "share of the chains, percent", yl=["0.01", "0.1", "1", "10"])
    c.path([f(x, math.log10(100 * num(0.96, x))) for x in (1, 140)], color=ONE, width=1.9)
