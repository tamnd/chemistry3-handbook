"""T6, Chapter 3, fig:sel-check-at-the-top. Three moments on the hill of B and three pairs of bars for the rate at which B is made and used."""

import math

from _t6 import B, FILL, MARK, RIGHT, WRONG, curve, mark, page, plot, rect, says, tint, words
from _t6_03 import BEST, hillt, same

from chb.figlib import FULL, figure


@figure("t6-03-check-at-the-top", size=(FULL, 2.9), kind="graph",
        alt="On the left the hill of B with three marks: 1 on the way up, 2 at the top and 3 on the way down. On the right three "
            "pairs of bars called P, Q and R. In P the bar for made is shorter than the bar for used. In Q made is much longer. In "
            "R both are equal.")
def views(c):
    page(c, FULL, 2.9)
    at = plot(c, (0.9, 1.4, 6.6, 6.2), (0, 8), (0, 1), (), (0, 0.5, 1), r"time", "B")
    curve(c, at, hillt, 0, 8, colour=B, width=2.6)
    times = (1.0, BEST, 6.0)
    for k, t in enumerate(times):
        x, y = at(t, hillt(t))
        mark(c, x, y, B, r=0.1)
        words(c, x + (0.35 if k == 0 else 0), y - 0.38, str(k + 1))
    top = math.exp(-times[0])
    same(math.exp(-BEST), 0.1 * hillt(BEST), 9)
    for k, (name, t) in enumerate((("P", times[2]), ("Q", times[0]), ("R", times[1]))):
        y = 5.4 - 1.75 * k
        a, u = math.exp(-t), 0.1 * hillt(t)
        words(c, 7.6, y, name)
        for dy, v, ink in ((0.27, a, RIGHT), (-0.27, u, WRONG)):
            rect(c, 8.1, y + dy - 0.2, 8.1 + 4.6 * v / top, y + dy + 0.2, colour=ink, width=0.9, fill=tint(ink, 0.55), layer=FILL)
    c.circle((8.3, 7.0), 0.09, color=RIGHT, fill=RIGHT, layer=MARK)
    words(c, 8.5, 7.0, "made", pos="right", colour=RIGHT)
    c.circle((10.2, 7.0), 0.09, color=WRONG, fill=WRONG, layer=MARK)
    words(c, 10.4, 7.0, "used", pos="right", colour=WRONG)
    says(c, 13.2, 0.3, "computed")
