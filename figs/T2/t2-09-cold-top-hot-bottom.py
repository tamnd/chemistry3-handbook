"""T2, Chapter 9, fig:dst-cold-top-hot-bottom. The share of benzene and the temperature on the twelve stages of our column."""

from _t2 import says
from _t2_09 import FEED, FULL, GREY, HEAT, MOLECULES, OUR, TEMPERATURES, dot, graph, page, words

from chb.figlib import figure


@figure("t2-09-cold-top-hot-bottom", size=(FULL, 3.45), kind="graph",
        alt="Two graphs with the stages 1 to 12 from top to bottom. The share of benzene falls from 0.88 to 0.04, slowly near stage 6. "
            "The temperature climbs from 82 to 109 degrees, slowly near both ends.")
def views(c):
    page(c, FULL, 3.45)
    k = list(range(1, 13))
    f = graph(c, (1.6, 1.4, 6.3, 7.7), (0, 1), (12.6, 0.4), [0, 0.2, 0.4, 0.6, 0.8, 1], k, "$x$, share of benzene", "stage", over=0)
    g = graph(c, (7.9, 1.4, 12.8, 7.7), (80, 112), (12.6, 0.4), [80, 90, 100, 110], k, "boiling point in °C", "stage", over=0)
    for a, xs, ink in ((f, [x for x, _ in OUR.floors], MOLECULES), (g, TEMPERATURES, HEAT)):
        lo, hi = (0, 1) if a is f else (80, 112)
        c.path([a(lo, OUR.feed), a(hi, OUR.feed)], color=FEED, width=1.0, dash="dashed")
        c.path([a(v, i) for v, i in zip(xs, k, strict=True)], color=ink, width=1.4)
        for v, i in zip(xs, k, strict=True):
            dot(c, a(v, i), ink)
    words(c, *f(0.02, 5.6), "feed", pos="right", colour=FEED)
    words(c, *f(0.98, 11.9), "boiler", pos="left", colour=GREY)
    words(c, *g(82, 11.9), "boiler", pos="right", colour=GREY)
    says(c, 12.8, 8.35, "computed")
