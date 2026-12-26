"""P5, Chapter 9, fig:cfl-missing. A leaf as you see it, as molecules see it, and as a sketch of levels."""

import math

from _p5_09 import FULL, GREEN_A, figure, leaf, page, photon, say, strip, tint, visible
from _shapes_09 import green_leaf

H = 2.6


@figure("p5-09-what-is-missing-makes-the-colour", size=(FULL, H), kind="three-views",
        alt="Three views. Left, a strip with all colours falls on a leaf, and under the leaf a strip comes out in which blue and most of the red are missing. Middle, a photon meets a flat molecule with a ring, and none leaves it. Right, a lower level and two upper levels: a long arrow for blue light and a short one for red light, and between them a dashed green arrow that ends where there is no level.")
def draw(c):
    page(c, FULL, H)
    for x, t in ((2.1, "what you see"), (6.75, "what a molecule does"), (11.2, "why")):
        say(c, x, 6.2, t, pos="center")
    for x in (4.35, 9.1):
        c.segment((x, 0.5), (x, 6.0), color="mutedtext", width=0.4)
    strip(c, 0.4, 3.8, 4.85, 5.4)
    c.arrow((2.1, 4.75), (2.1, 4.1), width=1.4)
    green_leaf(c, 2.25, 3.4, 1.05)
    c.arrow((2.1, 2.7), (2.1, 2.05), width=1.4)
    strip(c, 0.4, 3.8, 1.35, 1.9, 10 ** -leaf(2))
    say(c, 2.1, 0.8, "the rest", pos="center")
    # the dye as a flat ring with a tail
    x, y = 6.75, 3.0
    for k in range(4):
        q = math.radians(45 + 90 * k)
        a, b = x + 0.62 * math.cos(q), y + 0.62 * math.sin(q)
        c.polygon([(a + 0.27 * math.cos(q + math.radians(72 * j)), b + 0.27 * math.sin(q + math.radians(72 * j))) for j in range(5)], color=GREEN_A, width=1.4, fill=tint(GREEN_A, 0.75))
    c.circle((x, y), 0.62, color=GREEN_A, width=1.2, fill=None)
    c.circle((x, y), 0.17, color=GREEN_A, width=0.8, fill=tint(GREEN_A, 0.4))
    say(c, x, y - 0.42 - 0.95, "green dye", pos="center")
    photon(c, (5.0, 4.9), (6.2, 3.75), visible(660), waves=4, width=1.4)
    say(c, 5.75, 5.05, "red light goes in")
    say(c, x, 1.1, "none comes out", pos="center")
    # the levels
    for h in (1.4, 3.35, 4.55):
        c.segment((9.5, h), (12.0, h), width=1.5)
    say(c, 9.5, 0.95, "lower level")
    c.arrow((9.85, 1.4), (9.85, 3.33), color=visible(662), width=1.6)
    c.arrow((11.6, 1.4), (11.6, 4.53), color=visible(430), width=1.6)
    c.arrow((10.72, 1.4), (10.72, 3.85), color=visible(535), width=1.3, dash="dashed")
    c.segment((10.45, 3.85), (11.0, 3.85), color="mutedtext", width=0.5, dash="dotted")
    say(c, 12.05, 4.55, "blue")
    say(c, 12.05, 3.35, "red")
    say(c, 10.72, 5.05, "green: no level", pos="center", color="mutedtext")
    c.segment((10.72, 4.82), (10.72, 3.95), color="mutedtext", width=0.4)
