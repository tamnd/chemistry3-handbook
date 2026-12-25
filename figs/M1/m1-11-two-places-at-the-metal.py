"""M1, Chapter 11, fig:tac-two-places. Two catalysts with two places each. In the first a half turn takes one place to the other, in the second a mirror does. Below, the patterns that follow."""

import math

from _m1_11 import CRYSTAL, GREY, ONE, THREE, comb, hands, page, panel, tint, words
from chb.figlib import FULL, figure


@figure("m1-11-two-places-at-the-metal", size=(FULL, 3.4), aspect="auto", kind="drawing",
        alt="Two panels with a metal in the middle and a place on each side. Left panel: a wall above the left place and one below the right place, and the methyl groups point down on the left and up on the right. Right panel: both walls are above, and both groups point down. Below, a chain with all groups on one side and a chain with groups in turn.")
def two_places_at_the_metal(c):
    page(c, FULL, 3.4)
    for x0, half, title in ((0.15, True, "joined by a half turn"), (6.95, False, "joined by a mirror")):
        panel(c, x0, 2.35, x0 + 6.35, 7.75, k=0.97)
        words(c, x0 + 0.05, 8.15, title, pos="right")
        m = (x0 + 3.17, 5.05)
        for s in (-1, 1):
            up = 1 if (s < 0 or not half) else -1
            x = m[0] + 1.75 * s
            c.polygon([(x - 0.8, m[1] + 0.75 * up), (x + 0.8, m[1] + 0.75 * up), (x + 0.8, m[1] + 2.0 * up), (x - 0.8, m[1] + 2.0 * up)], fill=tint(GREY, 0.7), color=GREY, width=1.1)
            words(c, x, m[1] + 1.38 * up, "wall")
            a, b = (x - 0.25 * s, m[1]), (x + 0.45 * s, m[1])
            c.segment(m, a, color=ONE, width=1.2, dash="dashed")
            for t in (-0.06, 0.06):
                c.segment((a[0], a[1] + t), (b[0], b[1] + t), color=ONE, width=1.4)
            q = (b[0] + 0.3 * s, m[1] - 0.95 * up)
            c.segment(b, q, color=ONE, width=1.5)
            for p in (a, b):
                c.circle(p, 0.12, fill=ONE, color="white", width=0.4)
            c.circle(q, 0.28, fill=ONE, color="white", width=0.6)
        if half:
            t = [(m[0] + 0.62 * math.cos(math.radians(a)), m[1] + 0.62 * math.sin(math.radians(a))) for a in range(110, 291, 10)]
            c.path(t, color=THREE, width=1.4)
            c.arrow(t[-2], t[-1], color=THREE, width=1.4)
        else:
            c.segment((m[0], 2.6), (m[0], 7.5), color=THREE, width=1.4, dash="dashed")
        c.circle(m, 0.32, fill=CRYSTAL, color="white", width=0.6)
        comb(c, x0 + 0.5, 1.2, "uuuuuuuu" if half else "udududud", step=0.62, high=0.42, r=0.12)
        words(c, x0 + 3.17, 0.3, "both places the same hand" if half else "the two places take opposite hands", colour=GREY)
