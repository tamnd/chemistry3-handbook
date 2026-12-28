"""B3, Chapter 4, fig:rpl-road. The road of one letter as a sketch: bind, close, join, open. No height is a measured value. The dashed road of a wrong letter has a shallower hole and a higher hill."""

import math
from itertools import pairwise

from _b3 import RIGHT, WRONG, page
from _b3_01 import words
from chb.figlib import FULL, figure

GOOD = [(0, 0), (1, -1.1), (1.9, -0.7), (2.9, -1.7), (4.1, 0.9), (5.3, -2.6), (6.2, -2.2), (7.2, -3.0)]
BAD = [(0, 0), (1, -0.35), (1.9, 0.15), (2.9, -0.25), (4.1, 2.3), (5.3, -1.5), (6.2, -1.1), (7.2, -1.9)]


def road(points):
    """A smooth way with a flat place at each point."""
    way = []
    for (a, u), (b, v) in pairwise(points):
        way += [(a + (b - a) * k / 16, u + (v - u) * (1 - math.cos(math.pi * k / 16)) / 2) for k in range(16)]
    return [*way, points[-1]]


@figure("b3-04-road-of-one-letter", size=(FULL, 2.9), aspect="auto", kind="energy-profile",
        alt="Two roads over hills, from the left to the right: bind, close, join, open. The road of the right letter goes down into a hole and over one middle hill. The dashed road of a wrong letter lies in a shallower hole and has a higher hill.")
def road_of_one_letter(c):
    page(c, FULL, 2.9)

    def at(p):
        return 1.1 + 1.62 * p[0], 3.95 + 0.98 * p[1]
    c.path([(0.7, 6.9), (0.7, 0.75), (13.2, 0.75)], color="#4B5563", width=1.0)
    words(c, 0.55, 7.1, "Gibbs energy, sketch", "right")
    c.path([at(p) for p in road(BAD)], color=WRONG, width=2.0, dash="dashed")
    c.path([at(p) for p in road(GOOD)], color=RIGHT, width=2.8)
    for k, (x, t) in enumerate(((1, "bind"), (2.9, "close"), (4.1, "join"), (6.2, "open"))):
        words(c, at((x, 0))[0], 0.35, f"{k + 1}. {t}")
    words(c, *at((4.75, 2.25)), "a wrong letter", "right", WRONG)
    words(c, *at((0.75, -2.3)), "the right letter", "right", RIGHT)
    words(c, at((0, 0))[0] - 0.2, 4.35, "outside", "right", "mutedtext")
    words(c, 13.2, at((0, -0.55))[1], "ready for the next", "left", "mutedtext")
