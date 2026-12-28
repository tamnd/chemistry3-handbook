"""T6, Chapter 6, fig:rwy-check-where-are-we. Check question: three lines for one curve."""

from _t6 import REMOVED, page, plot, says, words
from _t6_06 import LAST, blue, red

from chb.figlib import FULL, figure


@figure("t6-06-check-where-are-we", size=(FULL, 3.0), kind="graph",
        alt="One red curve and three blue lines that start at the same point of the axis. P is steep and crosses the curve twice. Q "
            "is flat and lies below the curve everywhere. R is between them and touches the curve once.")
def views(c):
    page(c, FULL, 3.0)
    at = plot(c, (1.5, 1.4, 9.2, 6.2), (297, 326), (0, 10), (300,), (), "temperature", "heat", tick=lambda v: "wall")
    red(c, at, 297, 326, top=10)
    for k, name, top in ((0.55, "P", 9.4), (0.13, "Q", 3.2), (LAST, "R", 6.9)):
        t, h = blue(c, at, k, top=top, right=325)
        p = at(t, h)
        words(c, p[0] + 0.3, p[1], name, colour=REMOVED)
    words(c, 9.9, 4.6, ["Three vessels,", "one mixture"], pos="right", gap=0)
    says(c, 13.2, 0.35, "computed, invented vessels")
