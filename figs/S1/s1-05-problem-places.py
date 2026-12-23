"""S1, Chapter 5, fig:clr-problem-places. Problem: two hoops and four places with numbers."""

from _s1 import Art, box, number, page
from _s1_05 import hoops_over

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-05-problem-places", size=(FULL, 2.2), kind="drawing",
        alt="Two hoops that lie over each other. Number 1 is in the hoop clear only, 2 in the middle, 3 in the hoop bends only, and 4 outside both.")
def problem_places(c):
    page(c, FULL, 2.2)
    a = Art(c)
    a.shape(box(0.05, 0.05, 13.41, 5.5, 0.3), "#FFF6E3", "#C9B99C", 1.0)
    hoops_over(c, (5.0, 2.45), (8.45, 2.45), (3.2, 2.1))
    for n, p in enumerate(((3.4, 2.45), (6.72, 2.45), (10.05, 2.45), (12.5, 0.75))):
        number(c, p, n + 1)
