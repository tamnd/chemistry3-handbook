"""Q1, Chapter 1, fig:col-next-question. Two clouds side by side, two that lie in each other, and a question mark."""

from _q1 import GREY, KINETIC, MINUS, PLUS, STRUT, page
from _q1_01 import cloud, nucleus

from chb.figlib import WIDE, figure


@figure("q1-01-next-question-two-atoms", size=(WIDE, 2.2), kind="drawing", aspect="auto",
        alt="Left, two round clouds of dots side by side, one blue and one orange. An arrow with a question mark leads to the right, "
            "where the two clouds lie in each other and take the room of one.")
def two_atoms(c):
    page(c, WIDE, 2.2)
    y = 3.3
    for x, colour, seed in ((1.6, PLUS, 1), (4.4, MINUS, 2), (8.75, PLUS, 1), (9.0, MINUS, 2)):
        cloud(c, (x, y), 0.5, n=300, seed=seed, out=2.8, color=colour)
        nucleus(c, (x, y), 0.07, sign=False)
    c.segment((6.15, y), (7.25, y), color=KINETIC, width=1.6, arrow="->")
    c.text((6.65, y + 0.2), "?", pos="above", gap=2, size="large", color=KINETIC)
    c.text((3.0, 0.95), STRUT + "two atoms, two rooms", pos="center")
    c.text((8.9, 0.95), STRUT + "two atoms, one room?", pos="center")
    c.text((8.9, 0.4), STRUT + "chairs do not do this", pos="center", color=GREY)
