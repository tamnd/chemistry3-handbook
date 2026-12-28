"""T6, Chapter 8, Section 4. A tank with a dead part and a short path: the picture, the curve and the conversion."""

import math

from _t6 import GREY, REAL, TANK, WRONG, curve, page, plot, says, tint, under, words
from _t6_08 import FULL, figure, pieces_x, same

H = 2.9
PAST, DEAD = 0.05, 0.12
X = pieces_x(PAST, DEAD)
same(X, 0.617, 3)


@figure("t6-08-pieces-to-curve", size=(FULL, H), kind="graph",
        alt="On the left a stirred tank with a grey dead corner of 12 percent of the volume and a pipe that takes 5 percent of the stream past it. On the right its curve: a needle at zero and then an exponential, beside the dashed curve of an ideal tank. The conversion for two chances is 0.617, and an ideal tank has 0.667.")
def way(c):
    page(c, FULL, H)
    x, y = 3.2, 2.9
    c.path([(x - 1.2, y), (x + 1.2, y), (x + 1.2, y + 1.7), (x - 1.2, y + 1.7)], closed=True, color=None, width=0, fill=tint(TANK, 0.78))
    c.path([(x - 1.2, y + 2.2), (x - 1.2, y), (x + 1.2, y), (x + 1.2, y + 2.2)], color=TANK, width=2.2)
    c.path([(x + 1.17, y + 0.04), (x + 1.17, y + 0.85), (x + 0.2, y + 0.04)], closed=True, color=WRONG, width=1.2, fill=tint(GREY, 0.4))
    c.segment((x, y + 0.95), (x, y + 2.6), color="ink", width=1.4)
    c.segment((x - 0.5, y + 0.95), (x + 0.5, y + 0.95), color="ink", width=2.6)
    c.arrow((0.3, y + 1.2), (x - 1.25, y + 1.2), width=1.4)
    c.arrow((x + 1.25, y + 1.2), (6.1, y + 1.2), width=1.4)
    c.path([(1.1, y + 1.2), (1.1, y - 0.55), (5.3, y - 0.55), (5.3, y + 1.12)], color=WRONG, width=1.6, arrow="->")
    words(c, x, y - 0.9, rf"{100 * PAST:.0f} \% of the stream goes past", colour=WRONG)
    words(c, x, 6.4, rf"{100 * DEAD:.0f} \% of the volume is dead", colour=WRONG)
    c.segment((x + 1.35, 6.2), (x + 0.95, y + 0.35), color=GREY, width=0.9)
    at = plot(c, (7.85, 2.35, 12.85, 5.4), (0, 3), (0, 1.45), (0, 1, 2, 3), (0, 0.5, 1), "time in units of $\\tau$", "$\\tau E$")
    b = (1 - PAST) / (1 - DEAD)
    f = lambda u: (1 - PAST) * b * math.exp(-b * u)  # noqa: E731
    under(c, at, f, 0, 3, REAL, share=0.82)
    curve(c, at, f, 0, 3, REAL, width=2.2)
    curve(c, at, lambda u: math.exp(-u), 0, 3, GREY, width=1.3, dash="dashed")
    c.segment(at(0.025, 0), at(0.025, 1.45), color=REAL, width=4.0)
    words(c, 11.4, 4.4, f"$X = {X:.3f}$")
    says(c, 13.3, 0.4, "computed for two chances; dashed: the ideal tank, with $X = 0.667$")
