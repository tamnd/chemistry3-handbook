"""P6, Chapter 6, fig:oph-points. The measured heat of the turning of hydrogen, and the sum for one kind of molecule."""

from _p6_06 import FACTOR, FULL, GREY, SMALL, curve, graph, one_kind, page, points, words

from chb.figlib import figure


@figure("p6-06-points-beside-the-curve", size=(FULL, 3.0), kind="graph",
        alt="Temperature from 0 to 400 kelvin, heat of the turning from 0 to 1.2 R. The line for one kind of molecule rises before 40 "
            "kelvin, has a hump of 1.10 at 69 and stays near 1. The 27 measured points rise slowly, from 0.1 at 80 kelvin to "
            "0.55 at 140 and to 1.0 above 300, with no hump.")
def f(c):
    page(c, FULL, 3.0)
    g = graph(c, (1.5, 1.35, 12.9, 6.75), (0, 400), (0, 1.25), [0, 100, 200, 300, 400], [0, 0.5, 1], "$T$ / K", r"$C_\mathrm{rot}\,/\,R$")
    c.segment(g(0, 1), g(400, 1), color=GREY, width=0.8, dash="dashed")
    curve(c, g, one_kind, 4, 400, FACTOR, "computed, one kind of molecule", (92, 1.13))
    points(c, g, r=0.075)
    words(c, *g(200, 0.6), "measured", pos="right")
    best = max((one_kind(t / 10), t / 10) for t in range(500, 900))
    assert round(best[0], 2) == 1.10 and round(best[1]) == 69
    words(c, *g(4, 1.2), "hump", pos="right", size=SMALL, color=GREY)
    c.segment(g(36, 1.19), g(60, 1.11), color=GREY, width=0.5)
