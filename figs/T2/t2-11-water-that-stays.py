"""T2, Chapter 11, fig:scd-water-that-stays. The water that stays in wood, corn, durum wheat and table salt at 21 °C against the relative
humidity."""

from _t2 import GREY, MARK, MOLECULES, STILL, page, tint, words
from _t2_01 import graph
from _t2_11 import CORN, SAND, WHEAT, dot, wood
from chb.figlib import FULL, figure


@figure("t2-11-water-that-stays", size=(FULL, 3.3), kind="graph",
        alt="Three rows that climb from the left to the right, slowly at first and steeply near 100 percent: a line for wood, dots "
            "for corn and dots for wheat. The line for table salt lies on zero and jumps up at 75 percent.")
def views(c):
    page(c, FULL, 3.3)
    g = graph(c, (1.6, 1.4, 9.8, 7.0), (0, 100), (0, 25), [0, 20, 40, 60, 80, 100], [0, 5, 10, 15, 20, 25], "relative humidity in percent", "water that stays, in percent of the dry mass")
    c.path([g(h, wood(h)) for h in range(5, 94)], color=STILL, width=2.0)
    for h, v in CORN:
        dot(c, g(h, v), MOLECULES)
    for h, v in WHEAT:
        x, y = g(h, v)
        c.polygon([(x, y + 0.13), (x + 0.12, y - 0.08), (x - 0.12, y - 0.08)], fill=SAND, color=SAND, width=0.5, layer=MARK)
    c.path([g(0, 0), g(75, 0), g(75, 25)], color=GREY, width=1.8)
    words(c, 10.1, 6.6, "wood", pos="right", colour=STILL)
    c.segment((10.05, 6.6), g(92, wood(92)), color=tint(STILL, 0.4), width=0.6)
    dot(c, (10.2, 5.7), MOLECULES)
    words(c, 10.4, 5.7, "corn", pos="right", colour=MOLECULES)
    c.polygon([(10.2, 5.13), (10.32, 4.92), (10.08, 4.92)], fill=SAND, color=SAND, width=0.5, layer=MARK)
    words(c, 10.4, 5.0, "durum wheat", pos="right", colour=SAND)
    words(c, *g(73, 21.5), ["table salt", "turns to brine"], pos="left", colour="mutedtext")
    words(c, *g(22, 1.2), "table salt takes nothing", pos="right", colour="mutedtext")
    c.text((13.2, 0.3), "points measured, lines computed", pos="left", color="mutedtext", gap=0)
