"""B3, Chapter 5, fig:dmg-before-or-after. A change at one cell goes to all its daughters."""

from _b3 import page
from _b3_05 import tree, words
from chb.figlib import FULL, figure


@figure("b3-05-before-or-after", size=(FULL, 3.5), aspect="auto", kind="drawing",
        alt="Two trees of cells, each from one cell to sixteen in five rows. In the upper tree one cell of the second row is red, and so are all its daughters: eight of sixteen in the last row. In the lower tree all cells are white until the last row, where three single cells are red.")
def before_or_after(c):
    page(c, FULL, 3.5)
    if tree(c, 0.4, 5.2, 12.0, 3.1, {(1, 1)}) != 8:
        raise ValueError("an early change fills half of the row")
    if tree(c, 0.4, 0.55, 12.0, 3.1, {(4, 2), (4, 9), (4, 12)}) != 3:
        raise ValueError("three late changes")
    words(c, 0.2, 8.3, "changed before the test: 8 of 16", "right")
    words(c, 0.2, 3.65, "changed at the test: 3 of 16", "right")
    for y in (5.2, 0.55):
        words(c, 13.3, y, "test", "left", "mutedtext")
