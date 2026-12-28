"""B3, Chapter 4, fig:rpl-error-reader. One perfect gate, as many people have in mind, and the three fair ones that there are (shares of a review, Fijalkowska 2012)."""

from _b3 import RIGHT, WRONG, cross, hook, page, tint
from _b3_01 import panel, words
from chb.figlib import FULL, figure


def gate(c, x, y, ink, hole, name):
    """A wall with a hole; hole is half its height."""
    for a, b in ((y - 1.0, y - hole), (y + hole, y + 1.0)):
        c.polygon([(x - 0.13, a), (x + 0.13, a), (x + 0.13, b), (x - 0.13, b)], fill=ink, color=None)
    words(c, x, y - 1.3, name)


def dots(c, x, y, n, ink):
    for k in range(n):
        c.circle((x + 0.24 * (k % 4), y + 0.24 * (k // 4) - 0.12 * ((n - 1) // 4)), 0.075, fill=ink, color=None)


@figure("b3-04-error-perfect-reader", size=(FULL, 2.9), aspect="auto", kind="drawing",
        alt="Above, one wall stops all red dots, and a cross marks this picture as wrong. Below, three walls with holes stand in a row. Behind the first one some red dots are left, behind the second one fewer, and behind the third one none in this drawing, and a hook marks this picture as right.")
def perfect_reader(c):
    page(c, FULL, 2.9)
    for j, ink in enumerate((WRONG, RIGHT)):
        y = 5.6 - 3.65 * j
        panel(c, 0.1, y - 1.65, 13.4, y + 1.65, ink, 0.965)
        dots(c, 0.75, y, 16, WRONG)
        c.arrow((2.0, y), (2.75, y), color="ink", width=1.2)
        (cross if j == 0 else hook)(c, 12.6, y, 0.24 if j == 0 else 0.3)
    y = 5.6
    gate(c, 6.4, y, tint(WRONG, 0.3), 0.0, "one perfect reader")
    words(c, 9.0, y, "nothing wrong passes")
    y = 1.95
    for k, (name, n) in enumerate((("the pocket", 6), ("the second look", 1), ("the repair", 0))):
        x = 3.3 + 3.1 * k
        gate(c, x, y, RIGHT, (0.3, 0.2, 0.2)[k], name)
        if n:
            dots(c, x + 0.75, y, n, WRONG)
    words(c, 11.0, y + 0.25, "almost")
    words(c, 11.0, y - 0.2, "nothing")
