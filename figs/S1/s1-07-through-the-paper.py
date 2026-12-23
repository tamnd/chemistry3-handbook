"""S1, Chapter 7, fig:stk-through-the-paper. A sheet of paper lies between the magnet and the lid, and there is still a pull."""

from _s1 import Art, page, shadow, strip
from _s1_07 import held, lid, sheet_over

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-through-the-paper", size=(FULL, 2.3), kind="story",
        alt="Two pictures. One: a sheet of paper lies on a flat metal lid on the table, and the hand of the grandfather holds a dark grey magnet on it. Two: he has lifted the magnet, and the paper and "
            "the lid hang under it in the air.")
def through_the_paper(c):
    page(c, FULL, 2.3)
    for k, (x, _, _, _) in enumerate(strip(c, 2, FULL, 2.3, top=1.9)):
        y = (0.75, 2.05)[k]
        if k:
            shadow(Art(c, (x + 3.2, 0.95)), 1.7)
        a = Art(c, (x + 3.2, y), 1.15)
        lid(a)
        sheet_over(a)
        held(Art(c, (x + 3.2, y + 1.3), 0.9), arm=(2.7, 1.9))
