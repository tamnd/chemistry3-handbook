"""A2, Chapter 13, fig:wrg-aquatolide-space. The structure of today of aquatolide as balls and sticks, with the square in colour; still picture of the moving figure."""

from _a2_13 import FULL, SPACE, SPACE_BONDS, STRUT, elements, figure, page, space


@figure("a2-13-aquatolide-in-space", size=(FULL, 2.9), aspect="auto", kind="molecule-3d",
        alt="A cage of balls and sticks. Four carbon atoms with the numbers 2, 3, 9 and 10 make a bent square whose bonds are in colour. "
            "The atoms 1 and 11 make a bridge above it, from corner 2 to corner 10. The hydrogen atoms at the corners 2 and 10 point "
            "away from each other, one to the left and one to the right. Below hangs a ring of seven.")
def aquatolide_in_space(c):
    page(c, FULL, 2.9)
    space(c, SPACE, SPACE_BONDS, 10, 30, 0.84, (6.0, 4.12))
    c.circle((10.6, 4.2), 0.16, color="ink", width=0.7, fill=elements.colour("C"))
    c.text((10.95, 4.2), STRUT + "carbon", pos="right", gap=0)
    elements.atom(c, (10.6, 3.55), "O", 0.16, "none")
    c.text((10.95, 3.55), STRUT + "oxygen", pos="right", gap=0)
    elements.atom(c, (10.6, 2.9), "H", 0.12, "none")
    c.text((10.95, 2.9), STRUT + "hydrogen, two of 18", pos="right", gap=0)
