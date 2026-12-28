"""T6, Chapter 8, Section 2, question 2. A vessel with N = 0.7 beside one ideal tank."""

import math

from _t6 import REAL, TANK, curve, page, plot, says, under, words
from _t6_08 import FULL, figure, same, simpson

H = 2.6
# a needle-like early part and a slow rest: shares and means of two tanks side by side, so that the mean is 1 and the spread 1/0.7
P, M1 = 0.2, 0.075
M2 = (1 - P * M1) / (1 - P)


def e(x):
    return P / M1 * math.exp(-x / M1) + (1 - P) / M2 * math.exp(-x / M2)


same(simpson(lambda x: e(x) * x, 0, 40, 40000), 1, 3)
same(1 / (simpson(lambda x: e(x) * x * x, 0, 40, 40000) - 1), 0.7, 1)


@figure("t6-08-check-n-below-one", size=(FULL, H), kind="graph",
        alt="Two curves with the same mean. The dashed curve of one ideal tank starts at one and falls. The curve of the vessel starts more than three times as high with a needle, falls below the dashed curve within a tenth of the mean, and comes out above it only in the long tail.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 11.6, 5.0), (0, 4), (0, 3.4), (0, 1, 2, 3, 4), (0, 1, 2, 3), "time in units of the mean", "$\\tau E$")
    under(c, at, e, 0, 4, REAL, share=0.82, n=600)
    curve(c, at, e, 0, 4, REAL, width=2.2, n=600)
    curve(c, at, lambda x: 2.718281828 ** -x, 0, 4, TANK, width=1.6, dash="dashed")
    words(c, 3.6, 4.4, "the vessel: $N = 0.7$", pos="right")
    c.segment((3.5, 4.4), at(0.09, e(0.09)), color=REAL, width=0.9)
    words(c, 5.2, 3.5, "one ideal tank", pos="right", colour=TANK)
    c.segment((5.1, 3.45), at(0.78, 0.458), color=TANK, width=0.9)
    says(c, 13.3, 0.3, "computed for an invented vessel")
