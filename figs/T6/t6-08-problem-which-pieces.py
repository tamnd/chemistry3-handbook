"""T6, Chapter 8, exercises. A curve with two narrow hills."""

import math

from _t6 import REAL, curve, page, plot, says, under, words
from _t6_08 import FULL, figure, same, simpson

H = 2.5


def hill(t, m, s):
    return math.exp(-(t - m) ** 2 / (2 * s * s)) / (s * math.sqrt(2 * math.pi))


def e(t):
    return 0.3 * hill(t, 2, 0.3) + 0.7 * hill(t, 8, 0.5)


same(simpson(e, 0, 4, 2000), 0.3, 3)
same(simpson(e, 4, 11, 2000), 0.7, 3)


@figure("t6-08-problem-which-pieces", size=(FULL, H), kind="graph",
        alt="A curve E with two narrow hills. The first stands at 2 minutes and has the area 0.3. The second stands at 8 minutes and has the area 0.7. Between them the curve is at zero.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.65, 11.9, 4.8), (0, 11), (0, 0.62), (0, 2, 4, 6, 8, 10), (0, 0.2, 0.4, 0.6), "time in min", "$E$ in 1/min")
    under(c, at, e, 0, 11, REAL, share=0.75, n=400)
    curve(c, at, e, 0, 11, REAL, width=2.0, n=400)
    words(c, at(2.75, 0)[0], 3.4, "area 0.3", pos="right")
    words(c, at(9.0, 0)[0], 4.0, "area 0.7", pos="right")
    says(c, 13.3, 0.3, "invented curve")
