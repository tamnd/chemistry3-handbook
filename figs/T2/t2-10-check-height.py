"""T2, Chapter 10, fig:abx-check-height. One over the distance to the curve for two washes, for a check question."""

from _t2 import STILL, WATER, page, says, words
from _t2_10 import graph, under

from chb.figlib import FULL, figure

one = lambda y, phi: 1 / (y - (y - 0.1) / phi)


@figure("t2-10-check-height", size=(FULL, 2.9), kind="graph",
        alt="A graph with two falling curves of one over the distance against the share in the gas. The curve of wash A lies below "
            "the curve of wash B everywhere except at the left end.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.7, 1.4, 10.4, 5.9), (0, 2), (0, 11), [0, 0.5, 1, 1.5, 2], [0, 5, 10], "share $y$ in the gas in percent", r"$1/(y-y^*)$, for $y$ in percent")
    for phi, col, n in ((1.15, STILL, "B"), (3.0, WATER, "A")):
        under(c, g, lambda y, p=phi: one(y, p), 0.1, 2, col, k=0.86)
        c.path([g(y / 100, one(y / 100, phi)) for y in range(10, 201)], color=col, width=2.0)
        words(c, 10.65, g(2, one(2, phi))[1] + 0.05, n, pos="right", colour=col)
    says(c, 13.3, 0.3, "invented numbers")
