"""P6, Chapter 13, fig:nei-too-high. The mean mark of the sheet, exact and from the average neighbour."""

from _p6_13 import FULL, SMALL, TOP, WAY, average, endless, graph, page, words
from chb.figlib import figure


@figure("p6-13-too-high-by-three-quarters", size=(FULL, 2.9), kind="graph",
        alt="Temperature from 0 to 5, mean mark from 0 to 1. The exact curve stays near 1 and falls nearly upright to zero at "
            "2.269. The curve of the average neighbour falls earlier and rounder and gets to zero at 4.")
def f(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.3, 12.8, 6.4), (0, 5), (0, 1.05), [0, 1, 2, 3, 4, 5], [0, 0.2, 0.4, 0.6, 0.8, 1.0], r"$kT/\varepsilon_\mathrm{n}$", "mean mark")
    ts = [0.3 + (TOP - 0.3) * (1 - (1 - i / 300) ** 4) for i in range(300)]
    c.path([g(0, 1)] + [g(t, endless(t)) for t in ts] + [g(TOP, 0), g(5, 0)], color="ink", width=2.2)
    ts = [0.3 + 3.7 * (1 - (1 - i / 60) ** 2) for i in range(60)]
    c.path([g(0, 1)] + [g(t, average(t)) for t in ts] + [g(4, 0)], color=WAY, width=1.6, dash="dashed")
    words(c, *g(2.18, 0.35), "exact", pos="left")
    words(c, *g(3.5, 0.75), "average neighbour", pos="right", color=WAY)
    words(c, *g(2.33, 0.07), "2.269", pos="right", size=SMALL)
    words(c, *g(4.05, 0.07), "4", pos="right", size=SMALL, color=WAY)
