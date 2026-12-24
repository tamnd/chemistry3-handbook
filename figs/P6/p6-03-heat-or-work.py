"""P6, Chapter 3, fig:prt-heat-or-work. Two ways to give the same energy to ten molecules."""

from _p6_03 import ENERGY, FULL, SMALL, STORE, arrow, levels, page, words

from chb.figlib import figure


@figure("p6-03-heat-or-work", size=(FULL, 2.9), kind="drawing",
        alt="In the middle ten molecules on the levels 1, 4 and 9: six, three and one, with 27 units of energy. On "
            "the left, after heat, the levels are the same and five, three and two molecules sit on them. On the "
            "right, after work, there are again six, three and one, and all levels are higher. Both have 35 units.")
def f(c):
    page(c, FULL, 2.9)
    old, hot, rungs = (6, 3, 1), (5, 3, 2), (1, 4, 9)
    before, after = sum(a * b for a, b in zip(old, rungs)), sum(a * b for a, b in zip(hot, rungs))
    assert (before, after) == (27, 35)
    k = after / before
    for x, n, scale, s in ((0.6, hot, 1.0, "35 units"), (5.3, old, 1.0, "27 units"), (10.0, old, k, "35 units")):
        c.segment((x, 1.4), (x + 2.9, 1.4), color=STORE, width=0.6, dash="dashed")
        levels(c, x, x + 2.9, 1.4, 0.38 * scale, rungs, n, r=0.13)
        words(c, x + 1.45, 0.85, s)
    arrow(c, (5.0, 3.2), (3.75, 3.2), color=ENERGY)
    arrow(c, (8.5, 3.2), (9.75, 3.2), color=ENERGY)
    words(c, 4.38, 3.6, "heat", color=ENERGY)
    words(c, 9.12, 3.6, "work", color=ENERGY)
    words(c, 2.05, 6.8, "other shares", size=SMALL)
    words(c, 6.75, 6.8, "before", size=SMALL)
    words(c, 11.45, 6.8, "other levels", size=SMALL)
    words(c, 6.75, 0.3, "The dashed line is the energy zero of the count.", size=SMALL)
