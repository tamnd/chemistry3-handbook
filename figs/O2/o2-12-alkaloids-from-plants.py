"""O2, Chapter 12, fig:amn-alkaloids. A coffee twig with caffeine, and the bark of a tree with quinine."""

import math

import numpy as np
from _o2_12 import FILL, FLESH, RIGHT, _smooth, mole, page, tint, words

from chb.figlib import FULL, figure

H = 2.7
BARK = "#7C4A21"


def leaf(c, x, y, turn, long=1.25, wide=0.5):
    """A leaf with its stalk at (x, y)."""
    a = math.radians(turn)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    t = np.linspace(0, 1, 20)[:, None]
    half = wide / 2 * np.sin(math.pi * t ** 0.85)
    p = np.array([x, y])
    c.polygon(np.vstack([p + long * t * u + half * v, (p + long * t * u - half * v)[::-1]]), color=RIGHT, width=0.9, fill=tint(RIGHT, 0.65))
    c.path([p, p + 0.9 * long * u], color=RIGHT, width=0.8)


@figure("o2-12-alkaloids-from-plants", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, a twig of coffee with leaves and red berries, and the skeletal formula of caffeine. Right, a trunk with a strip of bark that comes off, a leaf twig, and the skeletal formula of quinine.")
def plants(c):
    page(c, FULL, H)
    twig = _smooth(np.array([(0.75, 1.0), (1.0, 2.4), (1.2, 4.0), (1.45, 6.0)]))
    c.path(twig, color=BARK, width=2.2)
    for x, y in ((0.95, 2.0), (1.13, 3.5), (1.32, 5.0)):
        leaf(c, x, y, 22, 1.15)
        leaf(c, x, y, 158, 0.85)
        for dx, dy in ((0.2, -0.22), (-0.17, -0.2), (0.03, -0.42)):
            c.circle((x + dx, y + dy), 0.17, n=30, color=FLESH, width=0.8, fill=tint(FLESH, 0.4))
    leaf(c, 1.45, 6.0, 70, 0.75, 0.35)
    mole(c, "caffeine", 4.2, 3.7, 0.68, color="ink")
    words(c, 4.1, 0.45, "caffeine", RIGHT)
    left = _smooth(np.array([(6.5, 0.9), (6.65, 2.5), (6.6, 4.5), (6.5, 6.5)]))
    right = _smooth(np.array([(8.0, 0.9), (7.85, 2.5), (7.9, 4.5), (8.05, 6.5)]))
    c.polygon(np.vstack([left, right[::-1]]), color=BARK, width=1.2, fill=tint(BARK, 0.6), layer=FILL)
    for x, y, h in ((6.85, 1.3, 0.9), (7.65, 1.4, 1.0), (6.82, 5.2, 0.8), (7.7, 5.3, 0.9), (7.25, 1.2, 0.6), (7.2, 5.9, 0.45)):
        c.path([(x, y), (x + 0.05, y + h / 2), (x - 0.02, y + h)], color=BARK, width=0.9)
    c.polygon(_smooth(np.array([(6.95, 2.4), (6.92, 3.6), (7.0, 4.8), (7.55, 4.8), (7.58, 3.6), (7.5, 2.4), (6.95, 2.4)])), color=BARK, width=0.9, fill=tint("#D97706", 0.7))
    c.polygon(_smooth(np.array([(7.0, 2.45), (7.5, 2.4), (8.0, 1.9), (8.25, 1.2), (7.9, 1.15), (7.55, 1.75), (7.0, 2.45)])), color=BARK, width=1.1, fill=tint(BARK, 0.35))
    mole(c, "quinine", 10.9, 3.75, 0.6, color="ink")
    words(c, 11.0, 0.45, "quinine", BARK)
