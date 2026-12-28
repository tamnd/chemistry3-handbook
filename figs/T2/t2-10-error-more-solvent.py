"""T2, Chapter 10, fig:abx-error-more-solvent. What a wash costs in a year against the water, with invented prices."""

from _t2 import MARK, RIGHT, STILL, WATER, page, says, words
from _t2_10 import K, LEAST, UNIT, graph, units

from chb.figlib import FULL, figure

tower = lambda m: 1000 * UNIT * units(m * LEAST / K)
pump = lambda m: 2000 * m * LEAST
best = min((tower(m / 100) + pump(m / 100), m / 100) for m in range(103, 300))
assert round(best[1], 1) == 1.6


@figure("t2-10-error-more-solvent", size=(FULL, 3.2), kind="graph",
        alt="A graph of invented costs against the water in units of the least amount. The cost of the tower falls, the cost of "
            "pump and heat rises along a straight line, and the sum has its lowest point at 1.6.")
def views(c):
    page(c, FULL, 3.2)
    g = graph(c, (1.9, 1.5, 9.8, 6.7), (1, 3), (0, 12000), [1, 1.5, 2, 2.5, 3], [0, 3000, 6000, 9000, 12000], "water, in units of the least", "cost in a year", yticklabels=["0", "3000", "6000", "9000", r"$12{,}000$"])
    for f, col, a, t in ((tower, STILL, 104, "tower"), (pump, WATER, 100, "pump and heat"), (lambda m: tower(m) + pump(m), "ink", 108, "sum")):
        c.path([g(m / 100, f(m / 100)) for m in range(a, 301) if f(m / 100) <= 12000], color=col, width=2.0)
        words(c, 10.05, g(3, f(3))[1], t, pos="right", colour=col)
    c.circle(g(best[1], best[0]), 0.11, fill=RIGHT, color=RIGHT, layer=MARK)
    c.segment(g(best[1], 0), g(best[1], best[0]), color=RIGHT, width=1.0, dash="dashed")
    words(c, *(g(best[1], best[0]) + (0.1, 0.55)), "the lowest", pos="right", colour=RIGHT)
    says(c, 13.3, 0.3, "invented prices")
