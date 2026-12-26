"""M1, Chapter 6, fig:gel-one-carrier-makes-more-than-one. Three chain numbers, thirty generations."""

import math

from _m1_06 import GREY, ONE, WRONG, graph, page, words

from chb.figlib import FULL, figure


@figure("m1-06-one-carrier-makes-more-than-one", size=(FULL, 2.9), kind="graph",
        alt="The mean number of links against the generation from 0 to 30, on an axis in factors of ten from 0.001 to 1000. For 0.8 the line falls to about 0.001. For 1.0 it stays at 1. For 1.2 it climbs to about 240.")
def one_carrier_makes_more_than_one(c):
    page(c, FULL, 2.9)
    f = graph(c, (0, 30), (-3, 3), (1.7, 1.25, 10.4, 6.6), range(0, 31, 5), range(-3, 4), "generation", "links in one generation, as a mean", yl=["0.001", "0.01", "0.1", "1", "10", "100", "1000"])
    for q, colour, dash, says in ((1.2, WRONG, "solid", "one makes 1.2"), (1.0, GREY, "dashed", "one makes 1.0"), (0.8, ONE, "solid", "one makes 0.8")):
        c.path([f(0, 0), f(30, 30 * math.log10(q))], color=colour, width=2.0, dash=dash)
        words(c, 10.55, f(30, 30 * math.log10(q))[1], says, colour, "right")
    assert round(1.2 ** 30) == 237 and 0.001 < 0.8 ** 30 < 0.0013
