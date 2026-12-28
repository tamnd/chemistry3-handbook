"""B3, Chapter 12, fig:pcr-real-curves. The twelve curves of Boggy and Woolf 2010 (CC BY, data/B3/real-curves) above their ground, on a log scale."""

import math

from _b3 import WRONG
from _b3_01 import plot, words
from _b3_12 import GLASSES, above, page
from chb.figlib import FULL, figure

INKS = dict(zip("345678", ("#6D28D9", "#1D4ED8", "#0E7490", "#15803D", "#B45309", "#9F1239"), strict=True))
NAMES = {"3": "$5 \\times 10^3$", "4": "$5 \\times 10^4$", "5": "$5 \\times 10^5$", "6": "$5 \\times 10^6$", "7": "$5 \\times 10^7$", "8": "$5 \\times 10^8$"}


@figure("b3-12-data-real-curves", size=(FULL, 3.1), aspect="auto", kind="graph",
        alt="Twelve curves in six pairs on a log scale against the cycle. Each climbs along a straight piece and bends over between 0.8 and 1.7. The pair with the most copies at the start climbs first, near cycle 9, the pair with the fewest near cycle 26. A red line at 0.1 crosses all of them.")
def real_curves(c):
    page(c, FULL, 3.1)
    at = plot(c, 1.3, 1.2, 10.3, 5.7, (0, 40), (-2.2, 0.5), [0, 5, 10, 15, 20, 25, 30, 35, 40], [-2, -1, 0], "cycle", "light above the ground", ywords=["0.01", "0.1", "1"])
    for g in GLASSES:
        up = above(g)
        first = max(k for k in range(int(GLASSES[g][1])) if up[k] < 0.0075) + 1
        c.path([at(k + 1, math.log10(up[k])) for k in range(first, 40)], color=INKS[g[1]], width=1.3)
    c.segment(at(0, -1), at(40, -1), color=WRONG, width=1.0, dash="dashed")
    words(c, at(0.5, 0)[0], at(0, -0.87)[1], "the line", "right", WRONG)
    words(c, 11.75, 6.75, "copies at", "right")
    words(c, 11.75, 6.33, "the start", "right")
    for k, g in enumerate("876543"):
        words(c, 11.75, 5.7 - 0.55 * k, NAMES[g], "right", INKS[g])
