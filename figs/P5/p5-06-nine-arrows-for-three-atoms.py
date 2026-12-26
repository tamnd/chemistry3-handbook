"""P5, Chapter 6, fig:nmd-nine. Nine ways to move three atoms: three carry away, three turn, three are dances."""

import math

from _p5 import SHAKE, TURN, page
from _p5_06 import BOND, bent, water, water_places, way

from chb.figlib import figure

WAYS = {"H2O": water()}


def mark(c, x, y, toward, colour):
    c.circle((x, y), 0.13, color=colour, width=1.1, fill="white", layer=4)
    if toward:
        c.circle((x, y), 0.035, color=colour, width=1.0, fill=colour, layer=4)
    else:
        for s in (-1, 1):
            c.segment((x - 0.085, y - 0.085 * s), (x + 0.085, y + 0.085 * s), color=colour, width=1.1, layer=4)


@figure("p5-06-nine-arrows-for-three-atoms", size=(5.3, 3.1), kind="drawing",
        alt="Nine small drawings of a water molecule in three columns. Left column, away: all atoms go sideways, all go up, all go to the reader. Middle column, turning: in the plane, about the upright line, and about the level line. "
            "Right column, dances: in step, bend, against each other.")
def nine(c):
    page(c, 5.3, 3.1)
    xs, ys = (2.3, 6.75, 11.2), (6.35, 3.95, 1.55)
    for x, words, colour in zip(xs, ("3 carry it away", "3 turn it", "3 are dances"), ("ink", TURN, SHAKE), strict=True):
        c.text((x, 7.55), r"\strut " + words, color=colour)
    for x in (4.5, 8.95):
        c.segment((x, 0.3), (x, 7.75), color="light", width=0.7)
    names = [["to the side", "up", "to you"], ["round in the page", "about the upright line", "about the level line"], ["in step", "bend", "against each other"]]
    size = 1.0
    scale = size / BOND
    middle = -2 * 1.008 / 18.011 * BOND * math.cos(math.radians(52.25))
    bend, low, high = WAYS["H2O"]
    for col, x in enumerate(xs):
        for n, y in enumerate(ys):
            colour = ("ink", TURN, SHAKE)[col]
            spots = bent(c, x, y + 0.45, size=size)
            c.text((x, y - 0.95), r"\strut " + names[col][n], size="small", gap=0)
            for k, ((px, py), (ax, ay)) in enumerate(zip(spots, water_places(), strict=True)):
                r = 0.28 if k == 0 else 0.2
                if col == 0 and n < 2:
                    way(c, px, py, r, 0.42 if n == 0 else 0, 0.34 if n == 1 else 0, colour)
                elif col == 1 and n == 0:
                    way(c, px, py, r, -0.45 * scale * (ay - middle), 0.45 * scale * ax, colour, least=0.05)
                elif col == 2:
                    dx, dy = (low, bend, high)[n][1][k]
                    way(c, px, py, r, 8 * scale * dx, 8 * scale * dy, colour)
                else:
                    side = 1 if col == 0 else (0 if n == 1 and k == 0 else (ax if n == 1 else ay - middle))
                    if side:
                        mark(c, px + (0.34 if k != 1 else -0.34), py + (0.12 if k == 0 else -0.16), side > 0, colour)
