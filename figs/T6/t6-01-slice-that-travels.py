"""T6, Chapter 1, section 3. A slice of liquid at four places of a tube, and the curve that it writes (the still picture of a moving one)."""

import math

from _t6 import A, TUBE, curve, mark, page, plot, says, words
from _t6_01 import FULL, figure, hundred, same
from _vessels import tube

H = 3.55


@figure("t6-01-slice-that-travels", size=(FULL, H), kind="graph",
        alt="Four squares of a hundred molecules stand over a tube, at the inlet and after 0.5, 1 and 2 chances. In the first all hundred are A, then 61, then 37, then 14. Below the tube the curve of the share of A falls through these four values.")
def way(c):
    page(c, FULL, H)
    x0, length = 1.7, 10.6
    at = plot(c, (x0, 1.1, x0 + length, 4.0), (0, 2), (0, 100), (0, 0.5, 1, 1.5, 2), (0, 50, 100), r"chances so far, $k\,V/\dot V$", r"A that is left, in \%")
    curve(c, at, lambda x: 100 * math.exp(-x), 0, 2, colour=TUBE, width=2.2)
    tube(c, x0, 5.25, length=length, h=0.42, reach=0.5)
    for u, left in ((0, 100), (0.5, 61), (1, 37), (2, 14)):
        same(100 * math.exp(-u), left, 0)
        p = at(u, 100 * math.exp(-u))
        mark(c, *p, TUBE)
        x = min(max(p[0], x0 + 0.6), x0 + length - 0.3)
        if u:
            c.segment((p[0], p[1] + 0.12), (p[0], 5.02), color="mutedtext", width=0.7, dash="dotted")
        hundred(c, x - 0.75, 5.75, 100 - left, step=0.15, r=0.052)
        words(c, x, 7.55, f"{left} A", colour=A)
        words(c, p[0] + 0.15, p[1] + 0.22, str(left), pos="right", colour=TUBE)
    says(c, 13.3, 8.6, "computed, first order")
