"""M1, Chapter 5, fig:flr-error-most-are-average. A hill around the mean and the Flory distribution with the same mean."""

import math

from _m1_05 import GREY, ONE, WRONG, cross, graph, num, page, words

from chb.figlib import FULL, figure


@figure("m1-05-error-most-are-average", size=(FULL, 2.75), kind="graph",
        alt="Two graphs of the share of the chains against the length from 0 to 150 units, both with a dashed line at the mean of 50. Left, with a cross: a hill with its top at the mean. Right: a curve that has its top at one unit and falls through the mean without a hill.")
def error(c):
    page(c, FULL, 2.75)
    for x0, law, ink, title in ((1.0, lambda x: 4 * math.exp(-((x - 50) ** 2) / (2 * 10 ** 2)), WRONG, "wrong for these chains"), (7.7, lambda x: 100 * num(0.98, x), ONE, r"the law for 98 \%")):
        f = graph(c, (0, 150), (0, 5), (x0, 1.25, x0 + 5.1, 5.2), range(0, 151, 50), range(6), "length, units", "")
        f.curve(law, 1, 150, color=ink, width=1.9, n=300)
        c.segment(f(50, 0), f(50, 5), color=GREY, width=1.1, dash="dashed")
        words(c, x0 - 0.1, 5.65, "chains, percent", pos="right")
        words(c, *f(150, 4.45), title, pos="left", colour=ink)
        words(c, *(f(46, 4.45) if ink == WRONG else f(54, 2.2)), "mean", pos="left" if ink == WRONG else "right", colour=GREY)
    cross(c, 5.8, 4.0, 0.2, WRONG)
    share = sum(num(0.98, x) for x in range(45, 56))
    assert round(100 * share) == 8 and round(100 * (1 - 0.98 ** 10)) == 18
