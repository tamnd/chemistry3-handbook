"""T6, Chapter 9, summary. React slowly and go deep, react fast and stay outside."""

# names
import math

from _t6 import A, FILL, page, says, tint, words
from _t6_09 import CLAY, ball, same

from chb.figlib import FULL, figure
# end

H = 2.9


@figure("t6-09-summary-deep-or-shallow", size=(FULL, H), kind="drawing",
        alt="Three beads that are cut open, tinted where A is. With the modulus 0.3 the tint is nearly the same everywhere and 95 percent work. With 1 it is paler in the middle and 67 percent work. With 5 only a rim is tinted and 19 percent work.")
def way(c):
    page(c, FULL, H)
    r, y = 1.55, 4.55
    for x, p, a, b in ((2.3, 0.3, "slow reaction", "95 percent work"), (6.75, 1, "between", "67 percent work"), (11.2, 5, "fast reaction", "19 percent work")):
        same(ball(p), float(b[:2]) / 100, 2)
        n = 40
        for i in range(n):
            q = 1 - i / n
            u = 3 * p * q
            v = math.sinh(u) / (q * math.sinh(3 * p))
            c.circle((x, y), r * q, fill=tint(A, 0.97 - 0.62 * v), color=None, width=0, layer=FILL)
        c.circle((x, y), r, color=CLAY, width=1.8)
        words(c, x, 6.6, a)
        words(c, x, 2.45, rf"$\varphi = {p}$")
        words(c, x, 1.85, b)
    c.arrow((1.0, 1.25), (12.5, 1.25), color="mutedtext", width=1.2)
    words(c, 6.75, 0.95, "")
    words(c, 0.3, 0.6, "larger bead, faster reaction, slower way inside", colour="mutedtext", pos="right", gap=0)
    says(c, 13.35, 0.6, "model")
