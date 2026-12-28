"""T2, Chapter 10, fig:abx-chances-as-an-area. The number of transfer units as the area under one over the distance to the curve."""

from _t2 import MOLECULES, page, words
from _t2_10 import PHI, Y_OUT, fall, graph, under, units

from chb.figlib import FULL, figure

inverse = lambda y: 1 / (y - (y - Y_OUT) / PHI)
N = units(PHI)
half = Y_OUT * fall(PHI, N / 2)
assert round(100 * half, 2) == 0.63 and round(100 * Y_OUT * inverse(Y_OUT)) == 100


@figure("t2-10-chances-as-an-area", size=(FULL, 3.2), kind="graph",
        alt="A graph of one over the distance between the share in the gas and the share at rest, against the share in the gas. The "
            "curve is high on the left, near 0.1 percent, and low on the right, near 2 percent. The area up to 0.63 percent is as "
            "large as the area beyond it.")
def views(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.7, 1.5, 10.6, 6.7), (0, 2), (0, 1100), [0, 0.5, 1, 1.5, 2], [0, 500, 1000], "share $y$ in the gas in percent", "$1/(y-y^*)$")
    under(c, g, lambda y: inverse(y / 100), 0.1, 100 * half, MOLECULES, k=0.62)
    under(c, g, lambda y: inverse(y / 100), 100 * half, 2, MOLECULES, k=0.84)
    c.path([g(y / 1000, inverse(y / 1e5)) for y in range(100, 2001, 5)], color=MOLECULES, width=2.0)
    for y in (0.1, 100 * half, 2):
        c.segment(g(y, 0), g(y, inverse(y / 100)), color=MOLECULES, width=0.9)
    words(c, *g(0.35, 170), "half")
    words(c, *g(1.2, 70), "half")
    words(c, *g(0.8, 750), ["the whole area is 6.4,", "the number of transfer units"], pos="right")
