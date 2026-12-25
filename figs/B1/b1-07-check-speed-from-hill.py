"""B1, Chapter 7, fig:enz-check-hill. Two hills of 90 and 67 kJ/mol on one scale, for a check question."""

from _b1 import STRUT, page
from _b1_07 import graph, way
from chb.figlib import FULL, figure

HILLS = (90, 67)                                           # kJ/mol


@figure("b1-07-check-speed-from-hill", size=(0.95 * FULL, 2.2), kind="graph",
        alt="Two energy profiles side by side on one scale in kilojoules per mole. Both begin at 0. The top of the first is at 90, the top of the second "
            "is at 67, and both end at minus 10.")
def draw(c):
    page(c, 0.95 * FULL, 2.2)
    for k, hill in enumerate(HILLS):
        at = graph(c, 1.2 + 5.9 * k, 0.95, 5.2, 3.85, (0, 10), (-20, 100), (), (0, 30, 60, 90), "way of the reaction",
                   "energy in kJ/mol" if k == 0 else "", fy=str if k == 0 else lambda _: "")
        c.path(way([(1.2, 0), (5, hill), (8.8, -10)], at), color="ink", width=2.0)
        for x, e in ((0.8, 0), (9.2, -10)):
            c.segment(at(x - 0.4, e), at(x + 0.4, e), color="ink", width=2.0)
        c.text((at(5, 0)[0], 2.4), STRUT + ("first" if k == 0 else "second"))
