"""P6, Chapter 7, fig:keq-floor-doors. The share of Y against the temperature, for ten times as many states."""

from _p6_07 import FULL, GREY, MANY, MARK, R, SMALL, curve, exp, graph, log, page, words

from chb.figlib import figure


def share(t):
    r = 10 * exp(-5000 / (R * t))
    return 100 * r / (1 + r)


HALF = 5000 / (R * log(10))
assert [round(share(t)) for t in (200, 500)] == [33, 75] and round(HALF) == 261


@figure("p6-07-floor-against-doors", size=(FULL, 2.6), kind="graph",
        alt="Temperature from 0 to 1500 kelvin, share of Y from 0 to 100 percent. The line is zero up to about 70 kelvin, goes through 33 at "
            "200, 50 at 261 and 75 at 500, and comes slowly near a broken line at 91 percent, ten of eleven.")
def f(c):
    page(c, FULL, 2.6)
    g = graph(c, (1.6, 1.35, 12.9, 5.7), (0, 1500), (0, 100), [0, 250, 500, 750, 1000, 1250, 1500], [0, 25, 50, 75, 100], "$T$ / K",
              "share of Y in \\%")
    top = 1000 / 11
    c.segment(g(0, top), g(1500, top), color=GREY, width=0.9, dash="dashed")
    words(c, *g(20, top + 5), "ten of eleven", pos="right", size=SMALL, color=GREY)
    curve(c, g, share, 12, 1500, MANY, width=1.8)
    for t in (200, HALF, 500):
        c.circle(g(t, share(t)), 0.09, color=MANY, fill="white", width=1.2, layer=MARK)
        x, y = g(t, share(t))
        words(c, x + 0.25, y - 0.22, f"{share(t):.0f} \\% at {t:.0f} K", pos="right", size=SMALL)
    words(c, *g(1480, 63), "the number of states decides", pos="left", size=SMALL, color=GREY)
    words(c, *g(230, 9), "in the cold the floor decides", pos="right", size=SMALL, color=GREY)
