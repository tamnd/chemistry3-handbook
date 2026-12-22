"""P1, Chapter 14, fig:sti-skin-of-water. A molecule inside water and one at its surface; a cube and a ball of one volume."""

import math
import random

from _p1_14 import HOT, PULL
from _p1_14b import BALL, fill, water

from chb.figlib import FULL, figure, tint

COLOURS = "real"
APART, HIGH = 1.0, 5.4
SPOTS = fill((0.5, 0.5, 11.5, HIGH), APART, 4, extra=1.1)


def near(p):
    return [q for q in SPOTS if 0 < math.dist(p, q) < 1.35 * APART]


INSIDE = min((p for p in SPOTS if len(near(p)) == 6), key=lambda p: math.dist(p, (3.2, 2.6)))
TOP = min((p for p in SPOTS if p[1] > HIGH - 0.1 and len(near(p)) == 4), key=lambda p: math.dist(p, (8.0, HIGH)))


@figure("p1-14-skin-of-water", size=(FULL, 2.5), panels=2, ratios=(2.0, 1.0), kind="particles",
        alt="Left: a crowd of water molecules that touch, with a level top and air above. A marked molecule inside has six "
            "neighbours around it, and arrows go to all of them. A marked molecule at the top has four, and its arrows go "
            "only to the sides and down. Right: a cube with 6.00 square centimetres and a ball of the same volume with 4.84.")
def skin_of_water(crowd, shapes):
    rnd = random.Random(8)
    for p in SPOTS:
        water(crowd, p, 360 * rnd.random(), r=0.33)
    for p, colour, words, x, y in ((INSIDE, PULL, "6 neighbours", 3.9, -0.65), (TOP, HOT, "4 neighbours", 7.7, HIGH + 1.0)):
        for q in near(p):
            d = math.dist(p, q)
            u = ((q[0] - p[0]) / d, (q[1] - p[1]) / d)
            crowd.arrow((p[0] + 0.45 * u[0], p[1] + 0.45 * u[1]), (p[0] + 1.15 * u[0], p[1] + 1.15 * u[1]), color="ink", width=1.8, layer=4)
        crowd.circle(p, 0.5, color=colour, width=2.4, layer=4)
        crowd.text((x, y), words, pos="center", color=colour)
    crowd.segment((INSIDE[0], -0.35), (INSIDE[0], INSIDE[1] - 0.5), color=PULL, width=1.2, layer=4)
    crowd.text((10.6, HIGH + 1.0), "air", pos="center")
    crowd.view(-0.1, 12.1, -1.0, HIGH + 1.5)
    e, k = 2.6, 0.38                                     # the edge of the cube, and how far its depth goes on the paper
    s = k * e
    x, y = 0.0, 4.4
    shapes.polygon([(x, y), (x + e, y), (x + e, y + e), (x, y + e)], fill=tint(PULL, 0.75), width=1.0)
    shapes.polygon([(x, y + e), (x + s, y + e + s), (x + e + s, y + e + s), (x + e, y + e)], fill=tint(PULL, 0.88), width=1.0)
    shapes.polygon([(x + e, y), (x + e + s, y + s), (x + e + s, y + e + s), (x + e, y + e)], fill=tint(PULL, 0.6), width=1.0)
    r = e * (3 / (4 * math.pi)) ** (1 / 3)
    shapes.circle((x + (e + s) / 2, 1.75), r, fill=tint(PULL, 0.75), width=1.0)
    for v, words in ((y + e / 2, "6.00 cm²"), (1.75, f"{BALL:.2f} cm²")):
        shapes.text((x + e + s + 0.4, v), words, pos="right")
    shapes.view(-0.3, 7.6, -0.1, 8.2)
