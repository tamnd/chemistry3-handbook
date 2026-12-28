"""T4, Chapter 2, fig:fed-check-cut-a-twig. An invented tree of the substance X with one branch that comes apart again."""

from _t4_02 import FULL, WRONG, band, figure, page, says, split, words


@figure("t4-02-check-cut-a-twig", size=(FULL, 2.4), kind="drawing",
        alt="An invented tree. The trunk X has 10 million tonnes. It gives A with 5, B with 3 and C with 2. The branch B comes apart into D with 2 and E with 1. A dashed red line cuts the branch D.")
def views(c):
    page(c, FULL, 2.4)
    s = 0.22
    band(c, (0.4, 2.8), (2.6, 2.8), 10 * s, k=0.4)
    words(c, 1.5, 2.8, ["X", "10"], colour="#FFFFFF")
    split(c, 2.6, 2.8, s, (5, 3, 2), 6.0, (4.6, 2.7, 0.9))
    words(c, 6.2, 4.6, "A 5: bottles", pos="right")
    words(c, 6.2, 2.7, "B 3", pos="right")
    words(c, 6.2, 0.9, "C 2: paint", pos="right")
    band(c, (7.0, 2.7), (7.7, 2.7), 3 * s)
    split(c, 7.7, 2.7, s, (2, 1), 10.4, (3.3, 1.9))
    words(c, 10.6, 3.3, "D 2: shoes", pos="right")
    words(c, 10.6, 1.9, "E 1: glue", pos="right")
    c.segment((9.55, 2.65), (9.55, 3.75), color=WRONG, width=2.0, dash="dashed")
    words(c, 9.55, 4.05, "cut here", colour=WRONG)
    says(c, 13.4, 5.65, "invented numbers, million tonnes of X")
