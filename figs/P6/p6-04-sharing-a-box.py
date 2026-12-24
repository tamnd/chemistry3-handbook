"""P6, Chapter 4, fig:mon-sharing. Three counts of three beads in ten boxes."""

from math import comb

from _p6_04 import FULL, GREY, MANY, SMALL, disc, many_bar, page, rect, words

from chb.figlib import figure


@figure("p6-04-sharing-a-box", size=(FULL, 2.6), kind="graph",
        alt="Three horizontal bars. At most one bead in a box: 120 ways. The division 1000/6 gives 166.7. Any number of "
            "beads in a box: 220 ways. Small rows of boxes show each rule.")
def f(c):
    page(c, FULL, 2.6)
    assert comb(10, 3) == 120 and comb(12, 3) == 220
    k = 5.6 / 220
    rows = (("at most one in a box", 120, "120", (1, 1, 0, 1)), ("the division $1000/6$", 1000 / 6, "166.7", None),
            ("any number in a box", 220, "220", (2, 0, 1, 0)))
    for i, (s, v, shown, sample) in enumerate(rows):
        y = 4.7 - 1.85 * i
        words(c, 0.4, y + 0.62, s, pos="right")
        if sample:
            for b, n in enumerate(sample):
                rect(c, 0.6 + 0.85 * b, y - 0.55, 1.45 + 0.85 * b, y + 0.1)
                for m in range(n):
                    disc(c, 1.025 + 0.85 * b + (m - (n - 1) / 2) * 0.36, y - 0.22, r=0.15)
        else:
            words(c, 0.6, y - 0.2, "no whole number", pos="right", size=SMALL, color=GREY)
        if sample:
            many_bar(c, 5.6, y - 0.4, 5.6 + k * v, y + 0.4)
        else:
            rect(c, 5.6, y - 0.4, 5.6 + k * v, y + 0.4, color=GREY, fill=GREY, k=0.85)
        words(c, 5.8 + k * v, y, shown, pos="right", color=MANY if sample else GREY)
    c.segment((5.6, 0.3), (5.6, 5.4), width=0.8)
