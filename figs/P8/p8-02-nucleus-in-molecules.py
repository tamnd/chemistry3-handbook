"""Sixty-six places of a close packing nearest to a point, each moved a little by chance (seed 4). The packing has the volume of a
molecule in liquid water, so the heap has the right size against its molecules."""

import math
import random

from _p8 import EDGE, GREY, STRUT, WATER, page, tint
from _p8_curve import NA, molar

from chb.figlib import FULL, MAIN, figure

COLOURS = "real"
V = molar(20) / NA * 1e27  # nm³ for one molecule
CELL = (4 * V) ** (1 / 3)
STAR = 0.777
assert round(4 / 3 * math.pi * STAR ** 3 / V) == 66


def heap():
    rnd = random.Random(4)
    mid = (0.21, 0.13, 0.08)
    at = []
    for i in range(-4, 5):
        for j in range(-4, 5):
            for k in range(-4, 5):
                if (i + j + k) % 2 == 0:
                    at.append(tuple(CELL / 2 * v - m * CELL for v, m in zip((i, j, k), mid, strict=True)))
    at = sorted(at, key=lambda p: math.hypot(*p))[:66]
    return [tuple(v + rnd.gauss(0, 0.03) for v in p) for p in at]


@figure("p8-02-nucleus-in-molecules", size=(FULL, 2.5), kind="particles",
        alt="A heap of 66 blue balls that is nearly round, 1.55 nanometres wide. To the right three rows: 65 molecules, the heap tends to fall "
            "apart; 66 molecules, the top of the hill; 67 molecules, it tends to grow.")
def nucleus(c):
    page(c, FULL, 2.5)
    s, x0, y0 = 2.75, 3.4, 3.6
    a, b = math.radians(25), math.radians(20)
    seen = []
    for x, y, z in heap():
        x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
        y, z = y * math.cos(b) - z * math.sin(b), y * math.sin(b) + z * math.cos(b)
        seen.append((z, x, y))
    seen.sort()
    lo, hi = seen[0][0], seen[-1][0]
    for z, x, y in seen:
        light = 0.25 + 0.5 * (z - lo) / (hi - lo)
        c.circle((x0 + s * x, y0 + s * y), s * 0.165, color=EDGE, width=0.8, fill=tint(WATER, light), layer=MAIN)
    w = s * STAR
    c.arrow((x0 - w, 0.95), (x0 + w, 0.95), color=GREY, width=1.0, both=True)
    c.text((x0, 0.5), "1.55 nm")
    for y, n, words in ((5.0, 65, "tends to fall apart"), (3.6, 66, "the top of the hill"), (2.2, 67, "tends to grow")):
        c.text((8.2, y), STRUT + str(n), size="large", color=EDGE)
        c.text((8.9, y), STRUT + words, pos="right", gap=0)
    c.arrow((8.2, 4.0), (8.2, 4.6), color=GREY, width=1.2)
    c.arrow((8.2, 3.2), (8.2, 2.6), color=GREY, width=1.2)
