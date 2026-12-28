"""B3, Chapter 13, fig:sqc-problem-gap. Two orders with three repeats of 500 letters, and four reads below the first one, to scale."""

from _b3_01 import words
from _b3_12 import SHORT_ONE, page
from _b3_13 import row
from chb.figlib import FULL, figure

UNIT = 1.75 / 500
LONG = {"A": 1.3, "B": 600 * UNIT, "C": 1.5, "D": 1.2, "R": 1.75}


@figure("b3-13-problem-a-gap", size=(FULL, 2.5), aspect="auto", kind="story",
        alt="Two bars of pieces, A R B R C R D and A R C R B R D. Below the first one lie four blue bars: 150 letters inside the second R, 400 letters from the end of B into the second R, 700 letters from B through the second R into C, and 2000 letters from A through R, B and R into C.")
def a_gap(c):
    page(c, FULL, 2.5)
    x = 1.7
    words(c, 0.1, 5.95, "order 1", "right")
    b = row(c, x, 5.95, "ARBRCRD", longs=LONG)
    words(c, 0.1, 0.5, "order 2", "right")
    row(c, x, 0.5, "ARCRBRD", longs=LONG)
    for y, n, first in ((4.9, 150, b[3] + 0.6), (4.1, 400, b[3] - 250 * UNIT), (3.3, 700, b[3] - 100 * UNIT), (2.5, 2000, b[1] - 200 * UNIT)):
        c.segment((first, y), (first + n * UNIT, y), color=SHORT_ONE, width=3.2)
        words(c, first + n * UNIT + 0.15, y, f"{n} letters", "right")
    for p in b[1:-1]:
        c.segment((p, 2.2), (p, 5.6), color="#CBD5E1", width=0.7)
