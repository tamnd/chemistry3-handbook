"""T2, Chapter 11, fig:scd-error-straight-line. The sand of the opening question: the straight forecast and a curve with an invented bend."""

from _t2 import WATER, WRONG, cross, page, says, words
from _t2_01 import graph
from _t2_11 import OPENING, dot
from chb.figlib import FULL, figure


@figure("t2-11-error-straight-line", size=(FULL, 2.9), kind="graph",
        alt="A line falls straight from 20 grams and has 10 grams left at 10 hours. A dashed line goes on straight to zero at 20 "
            "hours. The real curve bends at 12 hours and still holds 3 grams of water at 20 hours.")
def views(c):
    page(c, FULL, 2.9)
    g = graph(c, (1.5, 1.4, 11.2, 6.1), (0, 40), (0, 21), [0, 10, 20, 30, 40], [0, 5, 10, 15, 20], "time in h", "water in g")
    c.path([g(t / 4, OPENING.water(t / 4)) for t in range(161)], color=WATER, width=2.1)
    c.segment(g(12, 8), g(20, 0), color=WRONG, width=1.5, dash="dashed")
    dot(c, g(10, 10), "ink")
    words(c, *g(10.8, 10.9), "half gone, after 10 h", pos="right")
    cross(c, *g(20, 0), r=0.17)
    words(c, *g(20.6, 5.7), "the curve bends, and the end comes long after", pos="right", colour=WATER)
    assert 2.9 < OPENING.water(20) < 3.0
    words(c, *g(8.2, 3.0), ["the straight", "forecast"], pos="right", colour=WRONG)
    says(c, 13.2, 0.3, "computed, the bend is invented")
