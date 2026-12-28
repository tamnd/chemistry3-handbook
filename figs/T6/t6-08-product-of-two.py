"""T6, Chapter 8, Section 1. E, what is left in a bag, and the product of the two."""

import math

from _t6 import A, REAL, curve, page, plot, says, under, words
from _t6_08 import BAG, FULL, figure, same, simpson, tanks_e

H = 2.55
N, KT = 3, 2.0


def product(x):
    return tanks_e(N, x) * math.exp(-KT * x)


same(simpson(product, 0, 12), 0.216, 3)


@figure("t6-08-product-of-two", size=(FULL, H), kind="graph",
        alt="Three small graphs over the time. The first is the curve E, a hill, with the area one. The second is the share of A that a bag keeps, which falls from one. The third is the product of the two, a small early hill, and the area under it is 0.216.")
def way(c):
    page(c, FULL, H)
    for x0, title, f, colour, note in ((0.75, "$E(t)$", lambda x: tanks_e(N, x), REAL, "area 1"), (5.2, "$\\mathrm{e}^{-kt}$", lambda x: math.exp(-KT * x), A, None), (9.65, "$E(t)\\,\\mathrm{e}^{-kt}$", product, BAG, "area 0.216")):
        at = plot(c, (x0, 1.75, x0 + 3.0, 4.6), (0, 3), (0, 1), (0, 1, 2, 3), (0, 1), "time in units of $\\tau$")
        if note:
            under(c, at, f, 0, 3, colour, share=0.6)
        curve(c, at, f, 0, 3, colour, width=2.0)
        words(c, x0 + 1.5, 5.75, title)
        if note:
            words(c, x0 + 2.25, 3.95, note, colour="mutedtext")
    words(c, 4.42, 3.1, r"$\times$")
    words(c, 8.88, 3.1, "$=$")
    says(c, 13.3, 0.3, "computed for three tanks in a row, two chances")
