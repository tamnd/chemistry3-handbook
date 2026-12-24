"""P6, Chapter 4, fig:mon-beads-alike. The six ways become one."""

from _p6_04 import FULL, GREY, MANY, SMALL, arrow, disc, named, page, rect, words
from itertools import permutations

from chb.figlib import figure


@figure("p6-04-three-beads-alike", size=(FULL, 2.2), kind="drawing",
        alt="Left the six rows of boxes with numbered beads, small. An arrow goes to one row on the right, in which the "
            "boxes 2, 5 and 9 hold beads that are all alike.")
def f(c):
    page(c, FULL, 2.2)
    a = 0.44
    for k, order in enumerate(permutations("123")):
        y = 4.55 - 0.72 * k
        for i in range(10):
            rect(c, 0.4 + a * i, y, 0.4 + a * (i + 1), y + 0.5, width=0.6)
        for i, s in zip((1, 4, 8), order):
            named(c, 0.4 + a * (i + 0.5), y + 0.25, s, r=0.17)
    words(c, 2.6, 0.45, "6 ways with numbers", size=SMALL)
    arrow(c, (5.2, 3.0), (6.5, 3.0), width=1.8, color=MANY)
    b = 0.62
    for i in range(10):
        rect(c, 6.9 + b * i, 2.65, 6.9 + b * (i + 1), 3.27)
        words(c, 6.9 + b * (i + 0.5), 3.55, str(i + 1), size=SMALL, color=GREY)
    for i in (1, 4, 8):
        disc(c, 6.9 + b * (i + 0.5), 2.96, r=0.2)
    words(c, 10.0, 0.45, "1 way without numbers", size=SMALL)
