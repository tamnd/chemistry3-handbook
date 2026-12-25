"""M1, Chapter 5, fig:flr-summary-one-probability. One chance, two curves and two averages for 95 percent."""

from _m1_05 import GREY, ONE, TWO, WRONG, cross, graph, num, page, share, squares, words

from chb.figlib import FULL, figure


@figure("m1-05-summary-one-probability", size=(FULL, 3.75), kind="graph",
        alt="Top: a row of squares; at each square the chain goes on with the chance p, or it stops with the chance one minus p. Bottom left: the share of the chains for 95 percent falls from its top at one unit, with a dashed line at the number average of 20 units. Bottom right: the share of the mass has its top at 20 units, and a dashed line stands at the mass average of 39 units.")
def one(c):
    page(c, FULL, 3.75)
    y, p = 8.45, 0.95
    x1 = squares(c, 1.6, y, 6, 0.75, ONE)
    words(c, 1.6, y + 0.65, "at each unit: go on, with the chance $p$", pos="right")
    cross(c, x1 + 0.25, y, 0.15, WRONG)
    words(c, x1 + 0.75, y, "or stop, with the chance $1-p$", pos="right")
    for x0, law, ink, name, say, mean, top, ticks in ((1.0, num, ONE, "chains, percent", "number average 20", 20, 6, [0, 2, 4, 6]), (7.7, share, TWO, "mass, percent", "mass average 39", 39, 3, [0, 1, 2, 3])):
        f = graph(c, (0, 100), (0, top), (x0, 1.25, x0 + 5.1, 6.0), range(0, 101, 20), ticks, "length, units", "")
        c.path([f(x, 100 * law(p, x)) for x in range(1, 101)], color=ink, width=1.9)
        c.segment(f(mean, 0), f(mean, 0.8 * top), color=GREY, width=1.1, dash="dashed")
        words(c, x0 - 0.1, 6.5, name, pos="right")
        words(c, *f(mean + 3, 0.76 * top), say, pos="right", colour=GREY)
    assert round(1 / (1 - p)) == 20 and round((1 + p) / (1 - p)) == 39
