"""T2, Chapter 1, fig:stw-check-which-crowd. Three crowds of 25, 100 and 400 steps, without their numbers."""

from _t2 import MOLECULES, SUGAR, WATER, says, words
from _t2_01 import graph, math, page

from chb.figlib import FULL, figure


@figure("t2-01-check-which-crowd", size=(FULL, 2.6), kind="graph",
        alt="Three heaps over the same axis of places. A is of middle width, B is the widest and lowest, and C is the narrowest and "
            "highest.")
def views(c):
    page(c, FULL, 2.6)
    g = graph(c, (1.4, 1.45, 12.4, 5.5), (-60, 60), (0, 0.09), [-60, -40, -20, 0, 20, 40, 60], [0, 0.04, 0.08], "place in steps",
            "share for each step of place")
    bell = lambda x, s: math.exp(-x * x / 2 / s / s) / s / math.sqrt(2 * math.pi)                     # noqa: E731
    for name, s, ink, at, dash in (("A", 10, WATER, (12, 0.0265), "solid"), ("B", 20, MOLECULES, (34, 0.0085), "dashed"), ("C", 5, SUGAR, (5.6,
            0.056), "solid")):
        c.path([g(x / 2, bell(x / 2, s)) for x in range(-120, 121)], color=ink, width=1.8, dash=dash)
        words(c, *g(*at), name, pos="right", colour=ink)
    says(c, 13.2, 0.25, "computed")
