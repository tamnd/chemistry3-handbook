"""P6, Chapter 2, fig:bol-six-molecules. Six molecules with six units: the three distributions."""

from _p6_02 import FULL, GREY, MANY, crowds, levels, many_bar, page, words

from chb.figlib import figure


@figure("p6-02-six-molecules-76-ways", size=(FULL, 2.7), kind="drawing",
        alt="Three ladders with six molecules each. All six on level 1: 1 way. Two, three and one molecule on the "
            "levels 0, 1 and 3: 60 ways. Four on level 0 and two on level 3: 15 ways. A bar beside each ladder "
            "shows the number of ways.")
def f(c):
    page(c, FULL, 2.7)
    for i, (counts, n) in enumerate(crowds(6, 6)):
        x = 0.75 + 4.5 * i
        levels(c, x, x + 1.9, 1.35, 1.35, (0, 1, 3), counts, r=0.12, names=True)
        many_bar(c, x + 2.35, 1.35, x + 2.8, 1.35 + 0.068 * n, won=n == 60)
        words(c, x + 2.57, 1.35 + 0.068 * n + 0.28, str(n), color=MANY)
        words(c, x + 1.1, 0.5, "{}, {}, {}".format(*counts))
    words(c, 0.3, 6.35, "energy in units", pos="right", color=GREY)
