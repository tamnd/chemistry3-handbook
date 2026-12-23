"""S2, Chapter 3, fig:bck-problem-where-is-the-water. Four empty pots with a mark at half their height."""

from _s2 import cards, page
from _s2_03 import clear_jug, pot
from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-03-problem-where-is-the-water", size=(FULL, 1.9), kind="drawing",
        alt="Four empty clear pots: a round bowl, a long box, a jug that stands, and a jug that leans to the side. A short orange mark on the bowl, the box and the "
            "jug that stands shows the half.")
def problem_where_is_the_water(c):
    page(c, FULL, 1.9)
    for k, a in enumerate(cards(c, 1.9, ["1", "2", "3", "4"])):
        if k < 2:
            b = a.sub((-0.05, 0.1), 0.88)
            pot(b, ("bowl", "box")[k], None)
            y, x = ((0.58, 1.03), (0.48, 1.46))[k]
        else:
            b = a.sub((-0.1, 0.1) if k == 2 else (-0.45, 0.35), 0.95, turn=0 if k == 2 else -24)
            clear_jug(b)
            y, x = 1.1, 0.68
        if k < 3:
            b.stroke([(x - 0.16, y), (x + 0.26, y)], "#D9662B", 4.0, soft=False)
