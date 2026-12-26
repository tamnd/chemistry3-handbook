"""M1, Chapter 5, fig:flr-straight-on-a-log-axis. The logarithm of the share of the chains is a straight line."""

import math

from _m1_05 import CASES, graph, num, page, words

from chb.figlib import FULL, figure


@figure("m1-05-straight-on-a-log-axis", size=(FULL, 3.0), kind="graph",
        alt="The share of the chains from 0.001 to 10 percent on a scale of factors of ten, against the length from 0 to 400 units. Three straight lines fall: the one for 90 percent is steep and ends near 90 units, the one for 98 percent is less steep, and the one for 99.5 percent is nearly flat.")
def log_lines(c):
    page(c, FULL, 3.0)
    f = graph(c, (0, 400), (-3, 1), (1.6, 1.25, 12.6, 6.7), range(0, 401, 50), range(-3, 2), "length, units", "share of the chains, percent", yl=["0.001", "0.01", "0.1", "1", "10"])
    for p, colour, dash in CASES:
        end = min(400, int(1 + (-3 - math.log10(100 * (1 - p))) / math.log10(p)))
        c.path([f(1, math.log10(100 * num(p, 1))), f(end, math.log10(100 * num(p, end)))], color=colour, width=1.8, dash=dash)
    words(c, *f(62, -1.0), r"90 \%", pos="right", colour=CASES[0][1])
    words(c, *f(215, -1.25), r"98 \%", pos="right", colour=CASES[1][1])
    words(c, *f(330, -0.62), r"99.5 \%", pos="right", colour=CASES[2][1])
