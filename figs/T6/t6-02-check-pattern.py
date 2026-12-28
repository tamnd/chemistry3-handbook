"""T6, Chapter 2, fig:rfd-check-pattern. Twelve leftovers of three fits: a bow, a scatter within the band, and a scatter without a pattern far outside of it. Invented."""

import math

from _t6 import GREY, page, plot, ring, words
from _t6_02 import band

from chb.figlib import FULL, figure


@figure("t6-02-check-pattern", size=(FULL, 2.6), kind="graph",
        alt="Three strips with twelve rings each and a grey band for the error of a reading. In (a) the rings form a bow, below, "
            "above and below the band. In (b) they scatter within the band. In (c) they scatter without a pattern, but most lie far "
            "outside the band.")
def views(c):
    page(c, FULL, 2.6)
    a = [-2.6 + 5.0 * math.sin(math.pi * (i + 0.4) / 11.8) + d for i, d in enumerate((0.1, -0.5, 0.4, 0, -0.3, 0.5, -0.2, 0.3, -0.4, 0.2, 0.3, -0.2))]
    b = [0.4, -0.7, 0.9, -0.2, -0.9, 0.3, 0.8, -0.5, 0.1, -0.8, 0.6, -0.3]
    d = [2.4, -1.6, 0.6, -2.9, 1.9, 3.0, -2.2, -0.4, 2.7, -3.1, 1.2, -1.8]
    for k, row in enumerate((a, b, d)):
        x = 0.8 + 4.35 * k
        at = plot(c, (x, 1.2, x + 3.5, 5.3), (0, 13), (-3.6, 3.6), (), (), "time", "")
        band(c, at, 0, 13, lambda t: -1, lambda t: 1)
        c.segment(at(0, 0), at(13, 0), color=GREY, width=0.8)
        for i, v in enumerate(row):
            ring(c, *at(i + 1, v))
        words(c, x + 1.75, 6.15, f"({'abc'[k]})")
    words(c, 0.1, 3.25, "0", pos="right", colour="mutedtext", gap=0)
