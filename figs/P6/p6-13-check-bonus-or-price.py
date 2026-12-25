"""P6, Chapter 13, fig:nei-check-bonus. Three filling curves for the reader to name."""

from _p6_13 import ENERGY, FACTOR, FULL, WAY, decades, full, graph, page, ring, words
from chb.figlib import figure


@figure("p6-13-check-bonus-or-price", size=(0.9 * FULL, 2.5), kind="graph",
        alt="Pressure from 0.001 to 1000 in powers of ten, share of full places from 0 to 1. Curve A rises steeply at 1. Curve B "
            "rises more slowly. Curve C rises to one half, stays flat there for a while and rises again.")
def f(c):
    page(c, 0.9 * FULL, 2.5)
    at, names = decades(-3, 3)
    g = graph(c, (1.4, 1.25, 11.3, 5.4), (-3, 3), (0, 1.05), at, [0, 0.5, 1.0], "pressure, as a multiple of the one that fills half", "share of full places", xticklabels=names)
    for name, b, color, dash, p in (("A", 9, ENERGY, "solid", (-0.32, 0.14)), ("B", 1, FACTOR, "dashed", (-0.95, 0.19)), ("C", 1 / 9, WAY, "solid", (-1.65, 0.3))):
        c.path([g(u / 50, full(10 ** (u / 50), b)) for u in range(-150, 151)], color=color, width=1.6, dash=dash)
        words(c, *g(*p), name, color=color, pos="left" if name == "C" else "right" if name == "A" else "left")
    assert round(ring(1, 1 / 9)[2], 2) == 0.73
