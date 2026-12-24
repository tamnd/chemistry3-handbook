"""P6, Chapter 2, fig:bol-check-top. Three distributions for a test by one exchange."""

from _p6_02 import FULL, WAY, levels, page, words

from chb.figlib import figure


@figure("p6-02-check-is-it-the-top", size=(FULL, 2.2), kind="drawing",
        alt="Three ladders with levels 0, 1 and 2. A has 20, 6 and 4 molecules, B has 19, 8 and 3, and C has 14, "
            "18 and 0.")
def f(c):
    page(c, FULL, 2.2)
    for i, (s, counts) in enumerate((("A", (20, 6, 4)), ("B", (19, 8, 3)), ("C", (14, 18, 0)))):
        x = 0.4 + 4.5 * i
        levels(c, x, x + 3.3, 1.2, 1.35, (0, 1, 2), counts, r=0.078)
        for e, n in enumerate(counts):
            words(c, x + 3.4, 1.2 + 1.35 * e, str(n), pos="right", color=WAY)
        words(c, x + 1.65, 0.5, s)
