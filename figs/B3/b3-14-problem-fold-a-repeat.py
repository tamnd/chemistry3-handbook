"""B3, Chapter 14, fig:cpr-problem-fold. An invented repeat; the reader writes the other strand and folds the first one."""

from _b3 import DNA, page, tint
from _b3_01 import words
from _b3_14 import row
from chb.figlib import FULL, figure


@figure("b3-14-problem-fold-a-repeat", size=(FULL, 1.3), aspect="auto", kind="drawing",
        alt="A strand of twelve letters, from 5 prime at the left to 3 prime at the right: GTCCAATAGGAC. Below it a second strand with twelve empty fields, 3 prime at the left and 5 prime at the right.")
def fold(c):
    page(c, FULL, 1.3)
    x, p = 2.8, 0.66
    row(c, x, 2.3, "GTCCAATAGGAC", p, 0.8, fills=dict.fromkeys(range(12), tint(DNA, 0.9)), line=DNA, width=0.9)
    row(c, x, 1.0, " " * 12, p, 0.8, line=DNA, width=0.9)
    for y, left, right in ((2.3, "5′", "3′"), (1.0, "3′", "5′")):
        words(c, x - 0.2, y, left, "left")
        words(c, x + 12 * p + 0.2, y, right, "right")
