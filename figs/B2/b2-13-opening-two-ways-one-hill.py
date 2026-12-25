"""B2, Chapter 13, opening two ways one hill."""

import math

from _b2_13 import DOWN, GATE, UP, bend, half, lines, page, sugar, words

from chb.figlib import FULL, figure

H = 2.8


def at(xs, ys, y):
    """Where the road, a Bezier curve, crosses the height y."""
    def b(p, t):
        return sum(math.comb(3, i) * t ** i * (1 - t) ** (3 - i) * p[i] for i in range(4))
    return b(xs, min((k / 500 for k in range(501)), key=lambda t: abs(b(ys, t) - y)))


@figure("b2-13-opening-two-ways-one-hill", size=(FULL, H), kind="drawing",
        alt="A hill with a sugar as a hexagon at the top and two half hexagons, pyruvate, at the bottom. A steep brown road leads down on the left side and gives 2 ATP. A longer blue road leads up on the right side and costs 6 phosphates. A gate stands on each road.")
def f(c):
    page(c, FULL, H)
    hill = [(0.4, 0.9)] + [(0.4 + 12.6 * k / 80, 0.9 + 4.4 * math.exp(-(((k / 80) - 0.45) / 0.2) ** 2)) for k in range(81)] + [(13.0, 0.9)]
    c.polygon(hill, fill="#EEF2E6", color="#A3B18A", width=1.0)
    sugar(c, 6.07, 5.75, 0.36)
    words(c, 6.6, 5.95, "glucose", pos="right")
    for x in (6.55, 7.35):
        half(c, x - 0.9, 0.45, 0.32)
    words(c, 6.95, 0.45, "2 pyruvate", pos="right")
    bend(c, [(5.6, 5.55), (4.2, 5.2), (3.6, 1.2), (4.9, 0.5)], DOWN, 2.4)
    bend(c, [(9.0, 0.45), (12.2, 0.7), (9.2, 4.2), (6.55, 5.5)], UP, 2.4)
    lines(c, 1.9, 4.3, ["down:", "makes 2 ATP"], DOWN)
    lines(c, 11.0, 4.3, ["up:", "costs 6 phosphates"], UP)
    for x, y in ((at([5.6, 4.2, 3.6, 4.9], [5.55, 5.2, 1.2, 0.5], 3.0), 3.0), (at([9.0, 12.2, 9.2, 6.55], [0.45, 0.7, 4.2, 5.5], 2.2), 2.2)):
        c.segment((x - 0.45, y), (x - 0.15, y), color=GATE, width=3.4)
        c.segment((x + 0.15, y), (x + 0.45, y), color=GATE, width=3.4)
    words(c, 6.6, 2.3, "which one is open?")
