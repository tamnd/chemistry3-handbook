"""F1, Chapter 11, fig:cha-bacterium. A cell with its 29 free ions, and a millilitre of water with sixty million million."""

import math
import random

from _f1_11 import HEAVY, IONS, LIGHT, MARK

from chb.figlib import FULL, figure, tint

D, L = 0.9, 2.66                       # um; a rod with round ends
assert abs(math.pi * D ** 2 / 4 * (L - D / 3) - 1.5) < 0.01


def in_rod(x, y, rim):
    """Is (x, y) inside the rod with its left end at 0 and its axis at 0, and at least `rim` from the wall?"""
    s = min(max(x, D / 2), L - D / 2)
    return math.hypot(x - s, y) < D / 2 - rim


@figure("f1-11-bacterium", size=(FULL, 2.1), kind="drawing",
        alt="On the left a rod with round ends, 2.7 micrometres long and 0.9 wide, with 29 dots inside. Its words are: 1.5 "
            "femtolitres at pH 7.5, 29 free ions. On the right a cube with an edge of one centimetre, full of water. Its words "
            "are: 1 millilitre at pH 7, 60,000,000,000,000 free ions.")
def bacterium(c):
    k = 2.55                           # cm in the drawing for 1 um
    c.rounded_rect(0, 0, k * L, k * D, k * D / 2, fill=tint(MARK, 0.85), color=MARK, width=1.6)
    rng, spots = random.Random(7), []
    while len(spots) < round(IONS):
        x, y = rng.uniform(0, L), rng.uniform(-D / 2, D / 2)
        if in_rod(x, y, 0.07) and all(math.hypot(x - u, y - v) > 0.13 for u, v in spots):
            spots.append((x, y))
    assert len(spots) == 29
    for x, y in spots:
        c.circle((k * x, k * (y + D / 2)), 0.1, fill=HEAVY, color="none", width=0)
    c.segment((0, -0.45), (k, -0.45), width=1.4)
    c.text((k + 0.15, -0.45), "1 µm", pos="right", gap=0)
    c.text((k * L / 2, 3.35), "1.5 fL at pH 7.5", pos="center")
    c.text((k * L / 2, 2.75), "29 free ions", pos="center", color=HEAVY)
    x, a, u, v = 10.2, 2.0, 0.7, 0.45
    c.polygon([(x, 0), (x + a, 0), (x + a, a), (x, a)], fill=tint(LIGHT, 0.7), width=0.9)
    c.polygon([(x, a), (x + a, a), (x + a + u, a + v), (x + u, a + v)], fill=tint(LIGHT, 0.85), width=0.9)
    c.polygon([(x + a, 0), (x + a + u, v), (x + a + u, a + v), (x + a, a)], fill=tint(LIGHT, 0.5), width=0.9)
    c.segment((x, -0.45), (x + a, -0.45), width=1.4)
    c.text((x + a + 0.15, -0.45), "1 cm", pos="right", gap=0)
    c.text((x + 1.35, 3.35), "1 mL at pH 7", pos="center")
    c.text((x + 1.35, 2.8), "60,000,000,000,000 free ions", pos="center", color=HEAVY)
