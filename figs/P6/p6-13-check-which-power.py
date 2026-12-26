"""P6, Chapter 13, fig:nei-check-power. Two power laws for the reader to name."""

from _p6_13 import BACK, FULL, GREY, MANY, WAY, decades, graph, page, words
from chb.figlib import figure


@figure("p6-13-check-which-power", size=(0.9 * FULL, 2.5), kind="graph",
        alt="Distance from the top from 0.0001 to 1, difference of liquid and vapour from 0.01 to 1, both in powers of ten. Two "
            "straight lines meet at 1. A ends at about 0.05 on the left, B at 0.01.")
def f(c):
    page(c, 0.9 * FULL, 2.5)
    g = graph(c, (1.9, 1.25, 11.0, 5.4), (-4, 0.1), (-2.1, 0.1), [-4, -3, -2, -1, 0], [-2, -1, 0], "distance from the top, as a part of its temperature",
              "difference of liquid and vapour", xticklabels=decades(-4, 0)[1], yticklabels=decades(-2, 0)[1])
    for name, k, color, dash in (("A", 0.3265, MANY, "solid"), ("B", 0.5, WAY, "dashed")):
        c.segment(g(-4, -4 * k), g(0, 0), color=color, width=1.6, dash=dash)
        words(c, *g(-3.2, -3.2 * k + (0.2 if name == "A" else -0.22)), name, color=color)
    for i in (-3, -2, -1):
        c.segment(g(i, -2.1), g(i, 0.1), color=GREY, width=0.3, layer=BACK)
    c.segment(g(-4, -1), g(0.1, -1), color=GREY, width=0.3, layer=BACK)
