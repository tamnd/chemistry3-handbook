"""S14, Chapter 9, fig:gec-inside-and-between. Thick bonds inside the molecules of water, and dots between them."""

import math

from _s14 import page
from _s14_09 import HOLD, WATER_FLAT, hold, sticks

from chb.figlib import FULL, figure

# Each dotted line goes on in the line of a bond O-H, from an H to an O with nothing in its way. The angles come from a search.
PLACES = ((1.0, 3.55, 30), (3.0, 3.25, 265), (5.1, 3.6, 70), (7.2, 3.2, 310), (1.35, 1.4, 240), (3.5, 1.2, 155), (5.5, 1.5, 185), (7.6, 1.15, 205))
LINKS = ((0, 1), (1, 4), (2, 6), (3, 2), (3, 7), (4, 0), (5, 6), (5, 1), (6, 3), (7, 6))         # (the one with the H, the one with the O)
RADIUS = {"H": 0.2, "O": 0.26}


@figure("s14-09-inside-and-between", size=(FULL, 1.85), kind="particles",
        alt="Eight water molecules close together. In each molecule two thick black lines join O and H. Rows of small teal dots run from an H of one molecule to the O of a neighbour. A key on the right "
            "says: thick line, a bond, inside the molecule; dots, the hold between the molecules.")
def liquid(c):
    page(c, FULL, 1.85)
    at = []
    for x, y, a in PLACES:
        at.append((x, y, a))
    spots = []
    for x, y, a in at:
        t = math.radians(a)
        spots.append([(s, x + 1.05 * (u * math.cos(t) - v * math.sin(t)), y + 1.05 * (u * math.sin(t) + v * math.cos(t))) for s, u, v in WATER_FLAT])
    for i, j in LINKS:
        o, q = spots[i][0], spots[j][0]
        p = min(spots[i][1:], key=lambda h: math.dist(h[1:], q[1:]))
        d, a, b = math.dist(p[1:], q[1:]), RADIUS["H"] + 0.1, RADIUS["O"] + 0.1
        u = ((q[1] - p[1]) / d, (q[2] - p[2]) / d)
        assert ((p[1] - o[1]) * u[0] + (p[2] - o[2]) * u[1]) / math.dist(p[1:], o[1:]) > 0.94, (i, j)
        hold(c, (p[1] + a * u[0], p[2] + a * u[1]), (q[1] - b * u[0], q[2] - b * u[1]))
    for x, y, a in at:
        sticks(c, (x, y), WATER_FLAT, ((0, 1), (0, 2)), turn=a, scale=1.05)
    c.segment((8.9, 0.4), (8.9, 4.3), color="light", width=0.8)
    c.segment((9.3, 3.4), (10.1, 3.4), width=3.0)
    c.text((10.3, 3.4), "a bond,", pos="right", gap=0)
    c.text((10.3, 2.95), "inside a molecule", pos="right", gap=0)
    hold(c, (9.3, 1.7), (10.1, 1.7))
    c.text((10.3, 1.7), "the hold", pos="right", gap=0, color=HOLD)
    c.text((10.3, 1.25), "between molecules", pos="right", gap=0, color=HOLD)
