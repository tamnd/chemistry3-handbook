"""A1, Chapter 2, fig:sep-what-leaves. Three kinds of things that a warm solid loses: water on its surface, water in its crystal, and something else."""

import numpy as np
from _a1_02 import STRUT, TITRANT, SAND, EDGE, go, grain, lines, page, round_way

from chb.figlib import FULL, figure

H = 2.45
BLUE = "#5B86B8"


def water(c, x, y, s=0.12):
    c.circle((x, y), s, n=24, fill="#BFD8F2", color=BLUE, width=0.8)


@figure("a1-02-what-leaves-first", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Three pictures. (a) A grain with small water balls on its outside; some fly off. (b) A regular crystal with a water ball in each cell; two leave it. (c) A leaf with "
            "water balls and brown triangles; both kinds rise from it. The triangles are the smell of mint.")
def leaves(c):
    page(c, FULL, H)
    rng = np.random.default_rng(2)
    x = 2.2
    grain(c, x, 2.3, 1.0, rng, width=1.0)
    for a in range(0, 360, 30):
        t = np.radians(a)
        water(c, x + 1.12 * np.cos(t), 2.3 + 1.12 * np.sin(t))
    for u, v in ((-0.9, 4.3), (0.0, 4.75), (0.85, 4.35)):
        water(c, x + u, v)
        go(c, (x + 0.75 * u, v - 0.85), (x + 0.95 * u, v - 0.2), color=BLUE, width=1.0)
    x = 6.7
    for i in range(4):
        for j in range(4):
            u, v = x - 1.2 + 0.8 * i, 1.1 + 0.8 * j
            c.polygon([(u - 0.13, v - 0.13), (u + 0.13, v - 0.13), (u + 0.13, v + 0.13), (u - 0.13, v + 0.13)], fill=SAND, color=EDGE, width=0.9)
            if i < 3 and j < 3 and (i, j) not in ((1, 2), (0, 2)):
                water(c, u + 0.4, v + 0.4)
    for u, v in ((-0.6, 4.55), (0.35, 4.7)):
        water(c, x + u, v)
        go(c, (x + u - 0.1, v - 0.95), (x + u, v - 0.2), color=BLUE, width=1.0)
    x = 11.2
    c.polygon(round_way([(x - 1.75, 1.5), (x - 0.9, 2.45), (x + 0.4, 2.7), (x + 1.75, 2.1), (x + 0.7, 1.2), (x - 0.6, 1.0)], 6), color="#3F6B2E", width=1.3, fill="#A9CF95")
    c.path([(x - 1.75, 1.5), (x, 1.85), (x + 1.75, 2.1)], color="#3F6B2E", width=0.9, smooth=True)

    def oil(u, v):
        c.polygon([(u - 0.14, v - 0.11), (u + 0.14, v - 0.11), (u, v + 0.15)], fill=TITRANT, color=None)

    for u, v in ((-0.8, 1.5), (0.2, 1.45), (0.95, 1.7), (-0.2, 2.25)):
        water(c, x + u, v, 0.1)
    for u, v in ((-0.35, 1.45), (0.55, 2.3), (-0.95, 2.0), (0.6, 1.5)):
        oil(x + u, v)
    for k, (u, v) in enumerate(((-1.1, 4.2), (-0.35, 4.65), (0.4, 4.3), (1.1, 4.7))):
        (water if k % 2 == 0 else oil)(*((c, x + u, v) if k % 2 == 0 else (x + u, v)))
        go(c, (x + 0.85 * u, v - 1.05), (x + 0.97 * u, v - 0.22), color=BLUE if k % 2 == 0 else TITRANT, width=1.0)
    for x, t in ((2.2, ("(a) water on", "the surface")), (6.7, ("(b) water with a place", "in the crystal")), (11.2, ("(c) water, and", "the smell of mint"))):
        lines(c, x, 0.4, t)
    c.text((11.2, 5.4), STRUT + "the triangles are menthol", color=TITRANT)
    c.text((4.45, 5.4), STRUT + "the balls are water", color=BLUE)
