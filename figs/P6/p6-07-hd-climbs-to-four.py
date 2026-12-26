"""P6, Chapter 7, fig:keq-curve. The computed constant and the measured points."""

from _p6_07 import FACTOR, FULL, GREY, POINTS, SMALL, curve, dots, graph, k_hd, page, words

from chb.figlib import figure


@figure("p6-07-hd-climbs-to-four", size=(FULL, 3.0), kind="graph",
        alt="Temperature from 0 to 2000 kelvin, constant K from 1 to 4.5. The computed line climbs from 1.34 at 50 kelvin over 2.07 at 83 and 3.26 "
            "at 298 to 3.90 at 1000 and 3.99 at 2000. The seventeen measured points from 83 to 742 kelvin lie around it. A broken line "
            "lies at 4.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.35, 12.9, 6.7), (0, 2000), (1, 4.5), [0, 250, 500, 1000, 1500, 2000], [1, 2, 3, 4], "$T$ / K", "$K$")
    c.segment(g(0, 4), g(2000, 4), color=GREY, width=1.0, dash="dashed")
    words(c, *g(1980, 4.18), "the cards", pos="left", color=GREY)
    curve(c, g, k_hd, 50, 2000, FACTOR, "computed, nothing fitted", (1050, 3.65), width=1.8)
    dots(c, g, POINTS, r=0.065)
    words(c, *g(250, 2.5), "measured", pos="right")
    words(c, *g(75, 1.3), "1.34 at 50 K", pos="right", size=SMALL, color=FACTOR)
