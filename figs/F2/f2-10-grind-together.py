"""F2, Chapter 10, fig:mel-grind. Two powders in a small mortar, and what the grains look like before and after."""

import math
import random

from _f2_04 import STEEL
from _f2_10 import CRYSTAL, STRANGER, crystal, tint

from chb.figlib import FULL, figure

BOWL = "#E4E2DC"


def cup(r, n=24):
    return [(r * math.cos(t), 0.78 * r * math.sin(t)) for t in [math.pi + math.pi * i / n for i in range(n + 1)]]


def grains(c, size, rnd):
    """A square full of grains of two kinds, in rows that are a little out of order."""
    step = 1.95 * size
    n = int(6.4 / step)
    for i in range(n):
        for k in range(n):
            x, y = (k + 0.5) * 6.4 / n, (i + 0.5) * 6.4 / n
            crystal(c, x + rnd.uniform(-0.05, 0.05), y + rnd.uniform(-0.05, 0.05), size * rnd.uniform(0.82, 1.0), rnd,
                    colour=STRANGER if rnd.random() < 0.5 else CRYSTAL, k=0.62)
    c.path([(-0.1, -0.1), (6.5, -0.1), (6.5, 6.5), (-0.1, 6.5)], closed=True, width=0.8)


@figure("f2-10-grind-together", size=(FULL, 2.3), panels=3, kind="drawing",
        alt="Three pictures. A small mortar with a pestle and two little heaps of powder of different colour in it. Then a square with coarse grains of two kinds, each as large as a "
            "fifth of the square. Then the same square with fine grains of both kinds, side by side everywhere.")
def grind(a, b, c):
    a.view(-4.0, 4.0, -3.6, 4.0)
    rnd = random.Random(6)
    a.path([(-1.6, -3.1), (1.6, -3.1), (1.1, -2.35), (-1.1, -2.35)], closed=True, fill=BOWL, width=0.9)
    a.path([*cup(3.3), *reversed(cup(2.75))], closed=True, fill=BOWL, width=0.9)
    a.path(cup(2.75), closed=True, fill="white", color=None)
    for side, colour in ((-1, CRYSTAL), (1, STRANGER)):
        for _ in range(26):
            t = rnd.uniform(0.12, 0.78)
            low = -0.78 * 2.75 * math.sqrt(1 - (0.9 * t) ** 2)
            crystal(a, side * 2.3 * t, low + 0.14 + rnd.uniform(0, 0.75) * (1 - t), 0.13, rnd, colour=colour, k=0.6)
    a.path(cup(2.75), width=0.9)
    a.segment((-3.3, 0), (-2.75, 0), width=0.9)
    a.segment((2.75, 0), (3.3, 0), width=0.9)
    u = (math.cos(math.radians(62)), math.sin(math.radians(62)))
    foot = (0.25, -1.55)
    side = (-u[1], u[0])
    out = [(0.42, 0.0), (0.45, 0.6), (0.2, 1.4), (0.24, 5.4), (0.0, 5.75)]
    pts = [(foot[0] + s * w * side[0] + h * u[0], foot[1] + s * w * side[1] + h * u[1]) for s, part in ((1, out), (-1, list(reversed(out)))) for w, h in part]
    a.path(pts, closed=True, fill=tint(STEEL, 0.75), width=0.9)
    a.caption = "a small mortar"
    for part, size, words, seed in ((b, 0.62, "coarse: few places touch", 3), (c, 0.185, "fine: they touch everywhere", 5)):
        part.view(-0.6, 7.0, -0.4, 7.2)
        grains(part, size, random.Random(seed))
        part.caption = words
