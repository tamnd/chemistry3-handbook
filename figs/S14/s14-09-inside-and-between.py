"""S14, Chapter 9, fig:gec-inside-and-between. Thick bonds inside the molecules of water, and dots between them."""

import math

from _s14 import page
from _s14_09 import HOLD, WATER_FLAT, hold, sticks

from chb.figlib import FULL, figure

PLACES = ((1.0, 3.55, 25), (3.1, 3.2, -35), (5.2, 3.7, 80), (7.1, 3.1, 5), (1.3, 1.45, 190), (3.4, 1.25, 60), (5.4, 1.6, 150), (7.5, 1.2, -70))
RADIUS = {"H": 0.2, "O": 0.26}


@figure("s14-09-inside-and-between", size=(FULL, 1.85), kind="particles",
        alt="Eight water molecules close together. In each molecule two thick black lines join O and H. Between neighbours run rows of small teal dots. A key on the right "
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
    for i in range(len(at)):
        for j in range(i):
            if math.dist(at[i][:2], at[j][:2]) < 2.45:
                p, q = min(((p, q) for p in spots[i] for q in spots[j] if p[0] != q[0]), key=lambda w: math.dist(w[0][1:], w[1][1:]))
                d, a, b = math.dist(p[1:], q[1:]), RADIUS[p[0]] + 0.1, RADIUS[q[0]] + 0.1
                u = ((q[1] - p[1]) / d, (q[2] - p[2]) / d)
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
