"""S14, Chapter 1, fig:tie-check-three-atoms. For the check question: a third hydrogen atom comes to two others."""

from _s14_01 import cloud, page, sign

from chb.figlib import WIDE, figure


@figure("s14-01-check-pull-or-push", size=(WIDE, 1.7), kind="drawing",
        alt="Three hydrogen atoms in a row with the letters A, B and C. Each has one plus in the middle and one minus in its cloud.")
def three_atoms(c):
    page(c, WIDE, 1.7)
    for k, (x, y, dx, dy) in enumerate(((2.0, 2.4, 0.6, 0.6), (5.3, 2.4, -0.5, 0.7), (8.6, 2.4, -0.2, -0.85))):
        cloud(c, (x, y), 1.35)
        sign(c, (x, y), True, 0.22)
        sign(c, (x + dx, y + dy), False, 0.16)
        c.text((x, 0.55), "ABC"[k], pos="center")
