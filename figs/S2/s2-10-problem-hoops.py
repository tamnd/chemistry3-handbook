"""S2, Chapter 10, fig:wtr-problem-hoops. Two hoops with one thing in the wrong hoop."""

from _s2 import Art, apple, hoops, page
from _s2_10 import cucumber, paper, pasta, wood

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-problem-hoops", size=(FULL, 3.2), kind="drawing",
        alt="Two hoops. In the hoop with the words much water are an apple, a cucumber and a block of wood. In the hoop with the words little water are "
            "sheets of paper and dry pasta.")
def problem_hoops(c):
    page(c, FULL, 3.2)
    hoops(c, [(3.45, 3.55, 3.3, 3.25), (10.0, 3.55, 3.3, 3.25)], ["much water", "little water"])
    wood(Art(c, (2.15, 3.9), 0.95))
    apple(Art(c, (4.75, 3.7), 1.1))
    cucumber(Art(c, (3.45, 1.45), 1.35))
    paper(Art(c, (10.0, 3.8), 1.3))
    pasta(Art(c, (10.0, 1.6), 1.35))
