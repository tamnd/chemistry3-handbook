"""F2, Chapter 4, fig:wei-one-millimetre. A layer of water 1 mm high in four tubes, and the same water as a cube, in one scale."""

import math

from _f2_04 import WATER, tint

from chb.figlib import FULL, figure

TOOLS = [("jug", 100.0), ("cylinder", 28.0), ("cylinder", 15.0), ("burette", 11.5)]
ML = [math.pi * d * d / 4 / 1000 for _, d in TOOLS]
assert [round(v, 2) for v in ML] == [7.85, 0.62, 0.18, 0.10]


@figure("f2-04-one-millimetre", size=(FULL, 2.3), kind="drawing",
        alt="Four flat round layers of water, each 1 millimetre high, with the widths of a jug, two cylinders and a burette, in one scale. Above each "
            "stands a cube of the same water: 7.85 millilitres, 0.62, 0.18 and 0.10 millilitres.")
def one_millimetre(c):
    c.view(0, 212, -26, 66)
    for (words, d), v, x, size in zip(TOOLS, ML, (54, 128, 163, 194), ("", "100 mL", "25 mL", "50 mL"), strict=True):
        r, flat, n = d / 2, 0.24, 60
        ell = [(math.cos(2 * math.pi * i / n), math.sin(2 * math.pi * i / n)) for i in range(n + 1)]
        c.path([(x + r * a, 8 + r * flat * b - 1) for a, b in ell], closed=True, fill=tint(WATER, 0.1), color=WATER, width=0.5)
        c.path([(x + r * a, 8 + r * flat * b) for a, b in ell], closed=True, fill=tint(WATER, 0.62), color=WATER, width=0.7)
        s, y, k = (1000 * v) ** (1 / 3), 27.0, 0.35
        c.polygon([(x - s / 2, y), (x + s / 2, y), (x + s / 2, y + s), (x - s / 2, y + s)], fill=tint(WATER, 0.5), color=WATER, width=0.7)
        c.polygon([(x - s / 2, y + s), (x + s / 2, y + s), (x + s / 2 + k * s, y + s + k * s), (x - s / 2 + k * s, y + s + k * s)], fill=tint(WATER, 0.75), color=WATER, width=0.7)
        c.polygon([(x + s / 2, y), (x + s / 2 + k * s, y + k * s), (x + s / 2 + k * s, y + s + k * s), (x + s / 2, y + s)], fill=tint(WATER, 0.3), color=WATER, width=0.7)
        c.text((x + 0.1 * s, y + 1.35 * s), f"{v:.2f} mL", pos="above", gap=3, color=WATER)
        c.text((x, -9.5), f"{d:g} mm", gap=0)
        c.text((x, -16.5), words, gap=0)
        if size:
            c.text((x, -23.5), size, gap=0)
