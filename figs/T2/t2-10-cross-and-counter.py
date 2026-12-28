"""T2, Chapter 10, fig:abx-cross-and-counter. One litre of solvent in three stages, crossed and in counter-flow."""

from _t2 import STILL, WATER, page, stage, words
from _t2_10 import left

from chb.figlib import FULL, figure

assert round(100 * 0.6**3, 1) == 21.6 and round(100 * left(2, 3), 1) == 6.7


@figure("t2-10-cross-and-counter", size=(FULL, 3.4), kind="drawing",
        alt="Two rows of three boxes. In the upper row water goes through all boxes and each box gets a fresh third of the solvent; "
            "21.6 percent of the acid stays. In the lower row the whole litre of solvent runs against the water; 6.7 percent stays.")
def views(c):
    page(c, FULL, 3.4)
    for y, t in ((5.6, "crossed"), (1.75, "counter-flow")):
        words(c, 0.3, y + 1.75, t, pos="right")
        for i in range(3):
            stage(c, 2.7 + 2.9 * i, y, 1.7, 1.1, "", upper=STILL, lower=WATER)
            words(c, 3.55 + 2.9 * i, y + 0.8, str(i + 1))
        for i in range(4):
            a = 1.5 if i == 0 else 1.5 + 2.9 * i
            c.arrow((a if i else 1.3, y + 0.25), (2.7 + 2.9 * i if i < 3 else 11.3, y + 0.25), color=WATER, width=1.8)
    for i in range(3):
        c.arrow((3.1 + 2.9 * i, 7.75), (3.1 + 2.9 * i, 6.7), color=STILL, width=1.2)
        c.arrow((4.0 + 2.9 * i, 6.7), (4.0 + 2.9 * i, 7.75), color=STILL, width=1.2)
        words(c, 3.0 + 2.9 * i, 7.35, r"$\frac{1}{3}$ L", pos="left", colour=STILL)
    for i in range(4):
        c.arrow((2.7 + 2.9 * i if i < 3 else 11.3, 2.55), (1.3 if i == 0 else 1.5 + 2.9 * i, 2.55), color=STILL, width=2.2)
    words(c, 11.45, 2.55, "1 L", pos="right", colour=STILL)
    words(c, 11.45, 5.85, r"21.6 \%", pos="right", colour=WATER)
    words(c, 11.45, 2.0, r"6.7 \%", pos="right", colour=WATER)
    words(c, 1.2, 5.85, "water", pos="left", colour=WATER)
    words(c, 1.2, 2.0, "water", pos="left", colour=WATER)
    words(c, 1.2, 2.55, "rich", pos="left", colour=STILL)
    c.segment((4.3, 0.75), (5.0, 0.75), color=WATER, width=1.8)
    words(c, 5.1, 0.75, "water with acid", pos="right", colour=WATER)
    c.segment((8.0, 0.75), (8.7, 0.75), color=STILL, width=1.8)
    words(c, 8.8, 0.75, "solvent", pos="right", colour=STILL)
