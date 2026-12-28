"""T6, Chapter 3, fig:sel-check-unequal-tanks. The same two tanks in two orders, with 1.5 and 0.5 chances."""

from _t6 import page, says, words
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-03-check-unequal-tanks", size=(FULL, 2.7), kind="drawing",
        alt="Two rows of two stirred tanks. In the upper row a large tank with 1.5 chances comes first and a small one with 0.5 "
            "chances second. In the lower row it is the other way round. A question mark stands at each outlet.")
def views(c):
    page(c, FULL, 2.7)
    for y, first in ((3.75, 1.5), (0.35, 0.5)):
        second = 2 - first
        place = {1.5: (2.7, 2.0), 0.5: (1.45, 1.05)}
        w1, h1 = place[first]
        w2, h2 = place[second]
        p = tank(c, 4.3, y, w=w1, h=h1, left=1 / (1 + first), arrows=False, reach=0.6, stir=False)
        q = tank(c, 9.4, y, w=w2, h=h2, left=1 / (1 + first) / (1 + second), feed=1 / (1 + first), arrows=False, reach=0.6, stir=False)
        c.arrow((p["in"][0] - 0.8, p["in"][1]), (p["in"][0] - 0.05, p["in"][1]), width=1.3)
        m = 6.75
        c.path([(p["out"][0] - 0.3, p["out"][1]), (m, p["out"][1]), (m, q["in"][1]), (q["in"][0] - 0.05, q["in"][1])], width=1.2, arrow="->")
        c.arrow((q["out"][0] - 0.3, q["out"][1]), (q["out"][0] + 0.4, q["out"][1]), width=1.3)
        words(c, q["out"][0] + 0.95, q["out"][1], r"$X = {?}$")
        words(c, 4.3, y + 0.35 * h1, f"{first:g}")
        words(c, 9.4, y + 0.35 * h2, f"{second:g}")
    says(c, 13.2, 6.5, "invented, the numbers are chances")
