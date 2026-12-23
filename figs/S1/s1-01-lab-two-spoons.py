"""S1, Chapter 1, fig:cho-two-spoons. The sheet for the marks of the lab, empty."""

from _s1 import Art, box, page, spoon
from _s1_01 import paper_spoon

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-01-lab-two-spoons", size=(FULL, 1.9), kind="drawing",
        alt="A sheet to fill in with two rows. At the left of the first row is the paper spoon, and at the left of the second row is the wooden spoon. "
            "Beside each is a long empty box for marks.")
def lab_two_spoons(c):
    page(c, FULL, 1.9)
    a = Art(c)
    for k in (0, 1):
        y = 2.45 - 2.4 * k
        a.shape(box(0.05, y, 4.2, y + 2.3, 0.25), "#FFF6E3", "#C9B99C", 1.0)
        a.shape(box(4.4, y, 13.41, y + 2.3, 0.25), "#FFFFFF", "#5B6472", 1.4)
    paper_spoon(Art(c, (2.12, 3.15), 0.78))
    spoon(Art(c, (3.75, 1.2), 0.84, turn=90), "wood")
