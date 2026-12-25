"""M1, Chapter 5, fig:flr-number-above-mass. The shares of the chains and of the mass for 98 percent, one above the other."""

from _m1_05 import GREY, ONE, TWO, graph, num, page, share, words

from chb.figlib import FULL, figure


@figure("m1-05-number-above-mass", size=(FULL, 3.6), kind="graph",
        alt="Two graphs one above the other with the same axis of lengths from 0 to 300 units, for 98 percent. Above: the share of the chains begins at its top of 2 percent and falls. Below: the share of the mass begins near zero, has its top of 0.74 percent at 50 units and falls slowly. A dashed line at 50 units goes through both.")
def both(c):
    page(c, FULL, 3.6)
    p = 0.98
    f = graph(c, (0, 300), (0, 2), (1.2, 5.65, 12.6, 8.4), range(0, 301, 50), [0, 1, 2], "", "share of the chains, percent")
    g = graph(c, (0, 300), (0, 0.8), (1.2, 1.25, 12.6, 3.95), range(0, 301, 50), [0, 0.4, 0.8], "length, units", "share of the mass, percent")
    c.path([f(x, 100 * num(p, x)) for x in range(1, 301)], color=ONE, width=1.9)
    c.path([g(x, 100 * share(p, x)) for x in range(1, 301)], color=TWO, width=1.9)
    c.segment(f(50, 0), f(50, 2), color=GREY, width=1.1, dash="dashed")
    c.segment(g(50, 0), g(50, 0.8), color=GREY, width=1.1, dash="dashed")
    words(c, *f(53, 1.72), "number average, 50 units", pos="right", colour=GREY)
    assert max(range(1, 400), key=lambda x: round(share(p, x), 12)) in (49, 50)
