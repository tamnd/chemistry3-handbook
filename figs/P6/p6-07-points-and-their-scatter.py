"""P6, Chapter 7, fig:keq-scatter. Each measured point against the computed line."""

from _p6_07 import FACTOR, FULL, GREY, POINTS, SMALL, dots, graph, k_hd, page, rect, words

from chb.figlib import figure

OFF = [(t, 100 * (k / k_hd(t) - 1)) for t, k in POINTS]
assert sum(abs(v) < 3.05 for _, v in OFF) == 9 and 3.5 < sum(abs(v) for _, v in OFF) / 17 < 4.5


@figure("p6-07-points-and-their-scatter", size=(FULL, 2.55), kind="graph",
        alt="Temperature from 0 to 800 kelvin, distance from the computed line from -15 to 15 percent. Nine of seventeen points lie in a band of 3 "
            "percent up or down. At 83 kelvin one point is 15 percent high and one 5 percent. At 670 kelvin one is 12 percent high "
            "and one 11 percent low.")
def f(c):
    page(c, FULL, 2.55)
    g = graph(c, (1.6, 1.35, 12.9, 5.6), (0, 800), (-16, 16), [0, 200, 400, 600, 800], [-10, 0, 10], "$T$ / K", "measured against the line, in \\%")
    a, b = g(0, -3), g(800, 3)
    rect(c, *a, *b, color=None, fill=FACTOR, k=0.8)
    c.segment(g(0, 0), g(800, 0), color=FACTOR, width=1.6)
    dots(c, g, OFF)
    words(c, *g(790, 4.7), "3 \\% up or down", pos="left", size=SMALL, color=GREY)
