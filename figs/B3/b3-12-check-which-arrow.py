"""B3, Chapter 12, fig:pcr-check-arrow. Four pairs of arrows on the same piece of DNA. A primer above the lower strand points to the right, one below the upper strand points to the left."""

from _b3 import page
from _b3_01 import words
from _b3_12 import OLD, TO_LEFT, TO_RIGHT, rungs, way
from chb.figlib import FULL, figure

ROWS = [[(5.2, "low"), (8.6, "up")], [(5.4, "up"), (8.4, "low")], [(4.6, "low"), (8.0, "low")], [(3.0, "low"), (12.0, "up")]]


@figure("b3-12-check-which-arrow", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Four rows with two old strands each. Row 1: the left arrow sits on the lower strand and points to the right, the right one sits on the upper strand and points to the left. Row 2: the left arrow points to the left and the right one to the right. Row 3: both arrows sit on the lower strand and point to the right. Row 4: like row 1, but the arrows are farther apart.")
def check_arrow(c):
    page(c, FULL, 3.4)
    for k, row in enumerate(ROWS):
        y = 7.35 - 2.12 * k
        words(c, 0.75, y, f"row {k + 1}")
        way(c, 1.6, 13.0, y + 0.55, OLD)
        way(c, 13.0, 1.6, y - 0.55, OLD, under=True)
        for x, where in row:
            if where == "low":
                rungs(c, x, x + 1.1, y - 0.5, y - 0.2)
                way(c, x, x + 1.1, y - 0.14, TO_RIGHT, 0.13)
            else:
                rungs(c, x - 1.1, x, y + 0.2, y + 0.5)
                way(c, x, x - 1.1, y + 0.14, TO_LEFT, 0.13, under=True)
