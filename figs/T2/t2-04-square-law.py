"""T2, Chapter 4, fig:mfx-square-law. Diameter, square and volume of a drop against the time, each as a share of its start."""

from _t2 import GREY, MARK, MOLECULES, SUGAR, WATER, page, says, words
from _t2_04 import graph

from chb.figlib import FULL, figure

assert [round(0.5**p, 2) for p in (0.5, 1, 1.5)] == [0.71, 0.50, 0.35]


@figure("t2-04-square-law", size=(FULL, 2.9), kind="graph",
        alt="Three curves from 1 to 0 against the time. The square falls on a straight line. The diameter stays high and drops at "
            "the end. The volume falls fast at first and slowly at the end. At half of the life they are 0.71, 0.50 and 0.35.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.6, 1.5, 9.4, 6.2), (0, 1), (0, 1), [0, 0.25, 0.5, 0.75, 1], [0, 0.25, 0.5, 0.75, 1], "time, as a share of the life", "share of the start")
    c.segment(g(0.5, 0), g(0.5, 0.71), color=GREY, width=0.7, dash="dashed")
    for p, colour, name, y in ((0.5, WATER, "diameter", 5.6), (1, MOLECULES, "its square", 4.7), (1.5, SUGAR, "volume", 3.8)):
        c.path([g(1 - (1 - k / 100) ** 2, (1 - k / 100) ** (2 * p)) for k in range(101)], color=colour, width=2.0)
        c.circle(g(0.5, 0.5**p), 0.09, fill=colour, color=colour, layer=MARK)
        words(c, 9.9, y, name, pos="right", colour=colour)
        words(c, 13.2, y, f"{0.5**p:.2f}", pos="left", colour=colour)
    words(c, 13.2, 6.35, "at half of the life", pos="left", colour="mutedtext")
    says(c, 13.2, 0.4, "computed")
