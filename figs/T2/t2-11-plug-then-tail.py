"""T2, Chapter 11, fig:scd-plug-then-tail. What is left in a cake against the fillings of clean water, for one cell, five cells and twenty
cells in a row."""

from _t2 import GREY, STILL, WATER, WRONG, page, says, tint, words
from _t2_01 import graph
from _t2_11 import left_in_cake
from chb.figlib import FULL, figure


@figure("t2-11-plug-then-tail", size=(FULL, 3.1), kind="graph",
        alt="Three falling curves over an axis from 0 to 3 fillings. The one for a single mixed cell falls slowly. The one for five"
            " cells falls faster. The one for twenty cells falls nearly straight to almost nothing after one filling.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.6, 1.4, 9.6, 6.6), (0, 3), (0, 1), [0, 1, 2, 3], [0, 0.25, 0.5, 0.75, 1], "fillings of clean water", "share of the old liquid that is left")
    c.path([g(0, 1), g(1, 0), g(3, 0)], color=GREY, width=1.2, dash="dashed")
    for n, ink in ((1, WRONG), (5, STILL), (20, WATER)):
        c.path([g(i / 60, left_in_cake(i / 60, n)) for i in range(181)], color=ink, width=2.0)
    words(c, *g(1.1, 0.46), "one cell: all is mixed", pos="right", colour=WRONG)
    words(c, *g(1.42, 0.13), "five cells", pos="right", colour=STILL)
    words(c, 9.9, 5.6, ["twenty cells push", "nearly like a cork"], pos="right", colour=WATER)
    c.path([(9.85, 5.6), (6.0, 5.6), g(0.62, left_in_cake(0.62, 20))], color=tint(WATER, 0.4), width=0.6)
    words(c, 9.9, 3.9, ["dashed: a", "perfect cork"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.3, "computed")
