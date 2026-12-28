"""T6, Chapter 12, check of section 1. Three mixtures."""

# names
from _t6 import LINE, page, panel, says, words
from _t6_12 import bubble, crowd, liquid

from chb.figlib import FULL, figure
# end

H = 2.2


@figure("t6-12-check-same-air", size=(FULL, H), kind="drawing",
        alt="Three panels P, Q and R, each with the same share of gas. P has many small bubbles, Q has fewer that are twice as wide, and R has a few large ones, twice as wide again.")
def way(c):
    page(c, FULL, H)
    for x0, name, n, r, seed in ((0.15, "P", 32, 0.14, 3), (4.65, "Q", 8, 0.28, 5), (9.15, "R", 2, 0.56, 11)):
        panel(c, x0, 0.65, x0 + 4.2, 5.45, name)
        liquid(c, x0 + 0.3, 0.95, x0 + 3.9, 4.75)
        for x, y, q in crowd([r] * n, x0 + 0.3, 0.95, x0 + 3.9, 4.75, seed=seed):
            bubble(c, x, y, q, width=1.0)
    says(c, 13.35, 0.25, "drawn as flat pictures of equal air")
