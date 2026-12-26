"""T2, Chapter 8, fig:eqs-build-a-cascade. Four stages without a way back, and four with one."""

from _t2 import STILL, WATER
from _t2_08 import CHAIN, down, page, pot, with_way_back, words

from chb.figlib import FULL, figure

BACKWARD = with_way_back(4)
FLOORS = down(2, 4, BACKWARD)[::-1]
assert round(BACKWARD, 3) == 0.929 and round(FLOORS[0][0], 3) == 0.5


@figure("t2-08-build-a-cascade", size=(FULL, 3.3), kind="apparatus",
        alt="Two rows of four pots. In the upper row only vapour goes from pot to pot, and each pot keeps its liquid. The vapour gets "
            "61, 72, 81 and 88 percent of A, and 6 of 100 mol are left. In the lower row the liquid of each pot flows back into the "
            "one before, and two of three parts of the last vapour go back. The product has 93 percent of A.")
def views(c):
    page(c, FULL, 3.3)
    for low, floors, name in ((4.95, [(x, y) for x, y, _ in CHAIN[:4]], "without a way back"), (0.75, FLOORS, "with a way back")):
        words(c, 0.3, low + 2.75, name, pos="right")
        for i, (x, y) in enumerate(floors):
            left = 0.9 + 2.45 * i
            w = 1.5
            pot(c, left, low, w, 1.75, x, up=y, fire=False)
            words(c, left + w / 2, low + 1.3, f"{100 * y:.0f} \\%")
            if i < 3:
                c.arrow((left + w, low + 1.3), (left + 2.45, low + 1.3), color=WATER, width=1.7)
            if low < 2 and i:
                c.arrow((left, low + 0.35), (left - 0.95, low + 0.35), color=STILL, width=1.7)
    c.arrow((9.75, 6.25), (11.0, 6.25), color=WATER, width=1.7)
    words(c, 11.15, 6.0, ["88 \\%, and", "6 of 100 mol"], pos="right")
    c.arrow((9.75, 2.05), (11.0, 2.05), color=WATER, width=1.7)
    c.path([(10.35, 2.05), (10.35, 1.1), (9.8, 1.1)], color=STILL, width=1.7, arrow="->")
    words(c, 11.15, 2.05, ["93 \\%, and one", "third of all", "the vapour"], pos="right")
    words(c, 10.55, 0.85, "two thirds", pos="right", colour=STILL)
    words(c, 1.65, 0.35, "large pot, 50 \\%", colour="mutedtext")
