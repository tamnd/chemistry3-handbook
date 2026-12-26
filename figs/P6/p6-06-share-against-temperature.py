"""P6, Chapter 6, fig:oph-share. The share of para hydrogen after a long rest."""

from _p6_06 import EVEN, FULL, GREY, MARK, SMALL, curve, graph, page, share, words

from chb.figlib import figure


@figure("p6-06-share-against-temperature", size=(FULL, 2.9), kind="graph",
        alt="Temperature from 0 to 300 kelvin, share of para from 0 to 100 percent. The line stays at 100 up to about 20 kelvin and "
            "falls to 25. Seven rings on it: 99.79 at 20.39 kelvin, 77.15 at 50, 50.40 at 77.36, 38.67 at 100, 28.60 at 150, "
            "25.96 at 200 and 25.07 at 298.15.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.35, 12.9, 6.5), (0, 310), (0, 108), [0, 50, 100, 150, 200, 250, 300], [0, 25, 50, 75, 100], "$T$ / K", "para in \\%")
    c.segment(g(0, 25), g(310, 25), color=GREY, width=0.8, dash="dashed")
    curve(c, g, lambda t: 100 * share(t), 3, 310, EVEN, width=1.8)
    for t in (20.39, 50, 77.36, 100, 150, 200, 298.15):
        v = 100 * share(t)
        c.circle(g(t, v), 0.09, color=EVEN, fill="white", width=1.2, layer=MARK)
        x, y = g(t, v)
        words(c, x + 0.17, y + 0.24, f"{v:.2f}", pos="right" if t < 290 else "left", size=SMALL)
    words(c, *g(5, 17), "one quarter", pos="right", size=SMALL, color=GREY)
