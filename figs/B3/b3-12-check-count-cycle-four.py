"""B3, Chapter 12, fig:pcr-check-four. Two patterns of the fourth cycle, a long strand and a short one, each with its primer."""

from _b3 import GREY, page
from _b3_01 import words
from _b3_12 import LONG_ONE, SHORT_ONE, TO_LEFT, TO_RIGHT, rungs, way
from chb.figlib import FULL, figure


@figure("b3-12-check-count-cycle-four", size=(FULL, 1.75), aspect="auto", kind="drawing",
        alt="Above a pale strand that begins at the place of the red primer and goes on far past the place of the blue one; a blue primer sits on it and points to the left. Below a dark strand between the two places; a red primer sits on its left end and points to the right.")
def check_four(c):
    page(c, FULL, 1.75)
    a, b = 3.6, 8.4
    for x, w in ((a, "place of the red primer"), (b, "place of the blue primer")):
        c.segment((x, 0.35), (x, 3.75), color=GREY, width=0.7, dash="dashed")
        words(c, x, 4.05, w, "center", colour="mutedtext")
    way(c, a, 13.0, 3.1, LONG_ONE)
    rungs(c, b - 0.9, b, 2.76, 3.05)
    way(c, b, b - 0.9, 2.7, TO_LEFT, under=True)
    c.text((7.2, 2.68), "?", gap=0)
    words(c, 3.3, 3.1, "a long strand", "left")
    way(c, b, a, 0.95, SHORT_ONE, under=True)
    rungs(c, a, a + 0.9, 1.0, 1.3)
    way(c, a, a + 0.9, 1.36, TO_RIGHT)
    c.text((4.8, 1.38), "?", gap=0)
    words(c, 3.3, 0.95, "a short strand", "left")
