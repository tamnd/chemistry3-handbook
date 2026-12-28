"""T6, Chapter 8, Section 1, question 2. Vessels P and Q with one mean."""

from _t6 import REAL, curve, page, plot, says, under, words
from _t6_08 import FULL, figure, row_x, tanks_e

H = 2.4
assert row_x(3, 8) > row_x(3, 1.5)


@figure("t6-08-check-early-ones", size=(FULL, H), kind="graph",
        alt="Two curves of the ages with the same mean, marked with a dashed line at one. Vessel P has a high early part and a long tail. Vessel Q has a narrow hill around the mean.")
def way(c):
    page(c, FULL, H)
    for x0, name, n in ((1.0, "P", 1.5), (7.85, "Q", 8)):
        at = plot(c, (x0, 1.65, x0 + 5.0, 4.5), (0, 3), (0, 1.2), (0, 1, 2, 3), (0, 1), "time in units of the mean", "$E$")
        under(c, at, lambda x, n=n: tanks_e(n, x), 0, 3, REAL, share=0.75)
        curve(c, at, lambda x, n=n: tanks_e(n, x), 0, 3, REAL, width=2.0)
        c.segment(at(1, 0), at(1, 1.2), color="ink", width=1.0, dash="dashed")
        words(c, x0 + 4.2, 4.3, f"vessel {name}")
    says(c, 13.3, 0.3, "computed, both with the mean 1")
