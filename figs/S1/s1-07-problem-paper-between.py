"""S1, Chapter 7, fig:stk-problem-paper-between. Problem: paper on a lid, and paper on a wooden board."""

from _s1 import Art, box, page, strip
from _s1_07 import held, lid, sheet_over

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-07-problem-paper-between", size=(FULL, 1.9), kind="drawing",
        alt="Two pictures. One: the hand of the grandfather holds the magnet on a sheet of paper that lies on a flat metal lid. Two: he holds the magnet on a sheet of paper that lies on a wooden board.")
def problem_paper_between(c):
    page(c, FULL, 1.9)
    for k, (x, _, _, _) in enumerate(strip(c, 2, FULL, 1.9, top=1.75)):
        a = Art(c, (x + 3.2, 0.6), 1.1)
        if k == 0:
            lid(a)
        else:
            a.made([(-2.2, 0.1), (2.2, 0.1), (1.75, 1.2), (-1.75, 1.2)], "wood")
            a.made(box(-2.2, -0.2, 2.2, 0.12, 0.02), "wood", seed=2)
        sheet_over(a, 1.9 if k == 0 else 1.4)
        held(Art(c, (x + 3.2, 1.85), 0.85), arm=(2.7, 1.8))
