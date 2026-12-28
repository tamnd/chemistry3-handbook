"""T6, Chapter 8, Section 5. A tank before a tube and a tank behind a tube, with one curve."""

import math

from _t6 import REAL, TANK, TUBE, page, plot, says, tint, under, words
from _t6_08 import FULL, figure

H = 2.9


@figure("t6-08-early-or-late", size=(FULL, H), kind="drawing",
        alt="Left, above: a stirred tank with a tube behind it, mixed at the start. Left, below: a tube with a stirred tank behind it, mixed at the end. Right: one curve for both, nothing until one space time and then an exponential fall. For second order the first gives 0.618 and the second 0.634.")
def way(c):
    page(c, FULL, H)
    for k, y in enumerate((5.2, 2.0)):
        xt, xr = (1.7, 3.3) if k == 0 else (5.3, 1.1)
        c.path([(xt - 0.6, y - 0.5), (xt + 0.6, y - 0.5), (xt + 0.6, y + 0.35), (xt - 0.6, y + 0.35)], closed=True, color=None, width=0, fill=tint(TANK, 0.75))
        c.path([(xt - 0.6, y + 0.7), (xt - 0.6, y - 0.5), (xt + 0.6, y - 0.5), (xt + 0.6, y + 0.7)], color=TANK, width=2.0)
        c.segment((xt, y - 0.2), (xt, y + 0.95), color="ink", width=1.3)
        c.segment((xt - 0.28, y - 0.2), (xt + 0.28, y - 0.2), color="ink", width=2.2)
        c.path([(xr, y - 0.25), (xr + 2.6, y - 0.25), (xr + 2.6, y + 0.25), (xr, y + 0.25)], closed=True, color=None, width=0, fill=tint(TUBE, 0.8))
        for s in (-1, 1):
            c.segment((xr, y + 0.25 * s), (xr + 2.6, y + 0.25 * s), color=TUBE, width=2.0)
        if k == 0:
            c.arrow((0.3, y), (1.05, y), width=1.3)
            c.arrow((2.35, y), (3.25, y), width=1.3)
            c.arrow((5.95, y), (6.75, y), width=1.3)
        else:
            c.arrow((0.3, y), (1.05, y), width=1.3)
            c.arrow((3.75, y), (4.65, y), width=1.3)
            c.arrow((5.95, y), (6.75, y), width=1.3)
        words(c, 3.5, y + 1.35, ("mixed early: tank first", "mixed late: tube first")[k])
        words(c, 3.5, y - 0.9, ("second order: $X = 0.618$", "second order: $X = 0.634$")[k], colour="mutedtext")
    at = plot(c, (8.3, 2.35, 12.9, 5.4), (0, 4), (0, 1.1), (0, 1, 2, 3, 4), (0, 1), "time in units of $\\tau$", "$\\tau E$")
    f = lambda x: math.exp(-(x - 1))  # noqa: E731
    under(c, at, f, 1, 4, REAL, share=0.8)
    c.path([at(0, 0), at(1, 0), at(1, 1), *[at(1 + 3 * i / 60, math.exp(-3 * i / 60)) for i in range(61)]], color=REAL, width=2.2)
    words(c, 11.2, 4.8, "one curve for both")
    says(c, 13.3, 0.35, "computed, each vessel with one $\\tau$")
