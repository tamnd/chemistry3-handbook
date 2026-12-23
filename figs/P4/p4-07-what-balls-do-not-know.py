"""P4, Chapter 7, fig:hit-balls. Four things that a hard ball leaves out: a shape, springs, a pull and the way back."""

from _p4_07 import FULL, INK, ONE, OTHER, READY, SHAPE, WARM, ball, both, card, label, page, pl

from chb.figlib import figure
from chb.figlib import particles as pt

H = 2.1


@figure("p4-07-what-balls-do-not-know", size=(FULL, H), kind="particles",
        alt="Four cards. A shape: a bent molecule of ozone. Springs inside: two atoms on a spring. A pull from far away: an ion and a molecule with a minus "
            "and a plus side. The way back: two arrows between two pairs of balls.")
def what_balls_do_not_know(c):
    page(c, FULL, H)
    y = 2.45
    for i, words in enumerate(("a shape", "springs inside", "a pull from far away", "the way back")):
        x0 = 0.3 + 3.27 * i
        card(c, x0, 0.45, x0 + 3.0, 4.95)
        label(c, x0 + 1.5, 4.5, words, INK, "center")
    pt.molecule(c, (1.8, y + 0.15), "O3", r=0.45)
    pl.spring(c, (4.35, y), (5.8, y), coils=6, width=0.32)
    ball(c, 4.15, y, 0.4, ONE)
    ball(c, 5.95, y, 0.4, ONE)
    both(c, (4.3, y - 0.95), (5.8, y - 0.95), color=INK)
    ball(c, 7.45, y, 0.4, WARM)
    label(c, 7.45, y, "+", WARM, "center", size="Large")
    ball(c, 9.3, y, 0.38, ONE, 0.75)
    label(c, 9.12, y, r"$-$", ONE, "center")
    label(c, 9.48, y, r"$+$", WARM, "center")
    c.arrow((8.85, y), (8.05, y), color=SHAPE, width=1.4)
    for x, a, b in ((10.75, ONE, OTHER), (12.55, SHAPE, READY)):
        for s, col in ((0.3, a), (-0.3, b)):
            ball(c, x, y + s, 0.3, col)
    c.arrow((11.25, y + 0.2), (12.05, y + 0.2), color=INK, width=1.3)
    c.arrow((12.05, y - 0.2), (11.25, y - 0.2), color=INK, width=1.3)
