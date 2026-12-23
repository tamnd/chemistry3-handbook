"""S2, Chapter 6, fig:dew-problem-which-leaks. Three cups with blue water. One cup leaks."""

from _s2 import cards, drop, page, spline
from _s2_06 import BLUE, BLUE_LINE, cup

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-06-problem-which-leaks", size=(FULL, 2.0), kind="drawing",
        alt=("Three cards, each with a clear plastic cup of blue water. A: clear drops on the outside. B: the cup is dry. C: blue drops run "
             "down the outside from a small hole, and the cup stands in blue water."))
def problem_which_leaks(c):
    page(c, FULL, 2.0)
    for k, a in enumerate(cards(c, 2.0, "ABC", per=3)):
        a = a.sub((0, 0.45), 1.0)
        if k == 2:
            a.shape(spline([(-1.5, 0.0), (-0.9, 0.28), (0.3, 0.3), (1.25, 0.15), (1.3, -0.12), (0.3, -0.32), (-1.0, -0.28)]), BLUE, BLUE_LINE, 1.1)
        cup(a, BLUE, BLUE_LINE, wet=0.0 if k else 0.6)
        if k == 2:
            a.dot((-0.72, 0.95), 0.07, "#23262E")
            for x, y, r in ((-0.8, 0.68, 0.11), (-0.85, 0.32, 0.12), (-0.98, 0.02, 0.1)):
                drop(a, (x, y), r, BLUE, BLUE_LINE)
