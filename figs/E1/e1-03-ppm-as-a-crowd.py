"""E1, Chapter 3, fig:tee-crowd. One red seat in 690: that is 1450 in a million."""

from _e1 import page, tint
from _e1_03 import STRUT

from chb.figlib import FULL, figure

COLS, ROWS = 46, 15
assert COLS * ROWS == round(1_000_000 / 1450) == 690


@figure("e1-03-ppm-as-a-crowd", size=(FULL, 1.95), kind="drawing",
        alt="A block of 690 small seats in 15 rows of 46. One of them is red, the others are grey. One in 690 is the same share as 1450 in a million.")
def crowd(c):
    page(c, FULL, 1.95)
    step = 0.275
    for i in range(COLS):
        for j in range(ROWS):
            p = (0.55 + step * i, 0.75 + step * j)
            red = (i, j) == (31, 9)
            c.circle(p, 0.1, color="#BE123C" if red else "#94A3B8", fill="#BE123C" if red else tint("#94A3B8", 0.6), width=0.4)
    c.text((6.73, 0.28), STRUT + "1 of 690 seats = 1450 of a million = 0.145 \\%")
