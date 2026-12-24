"""P7, Chapter 4, fig:lay-carbon-inside. A grain, a piece of it, and one pore. The pore and its ions are to scale."""

import math
import random

from _p7 import STRUT, WATER, electron, page, tint
from _p7_04 import plus, wet_ion

from chb.figlib import BACK, FULL, figure

CM, PORE, ION = 1.05, 2.0, 0.8                                              # cm for one nm; nm; nm
DARK = "#4A4F57"
rng = random.Random(12)


@figure("p7-04-carbon-inside", size=(FULL, 2.6), kind="drawing",
        alt="Three pictures. A black grain, 10 micrometres wide. A piece of it, 50 nanometres wide, dark with many narrow bent channels. One pore between two dark walls, 2 "
            "nanometres wide: plus signs in the walls, and minus ions with their water, each 0.8 nanometres wide, in front of them.")
def inside(c):
    page(c, FULL, 2.6)
    ring = [(1.95 + (1.25 + 0.16 * math.sin(3 * t) + 0.1 * math.sin(7 * t + 1)) * math.cos(t), 3.5 + (1.15 + 0.13 * math.cos(5 * t)) * math.sin(t))
            for t in (2 * math.pi * k / 90 for k in range(90))]
    c.path(ring, closed=True, width=0.8, fill=DARK)
    for _ in range(9):
        a, r = rng.uniform(0, 6.28), rng.uniform(0.1, 0.85)
        c.circle((1.95 + r * math.cos(a), 3.5 + r * math.sin(a)), rng.uniform(0.03, 0.08), color=None, fill="#C3C7CC")
    c.path([(2.2, 3.3), (2.4, 3.3), (2.4, 3.5), (2.2, 3.5)], closed=True, width=1.2, color="white")
    c.path([(4.5, 2.1), (7.3, 2.1), (7.3, 4.9), (4.5, 4.9)], closed=True, width=0.8, fill=DARK)
    for k in range(7):
        y, x = 2.32 + 0.4 * k, 4.5
        pts = [(x, y)]
        while x < 7.3:
            x = min(7.3, x + 0.28)
            y = min(4.8, max(2.2, y + rng.uniform(-0.16, 0.16)))
            pts.append((x, y))
        c.path(pts, width=3.2, color=tint(WATER, 0.7))
    for x, y in ((5.2, 2.45), (6.1, 3.0), (5.6, 3.65), (6.6, 4.1), (5.0, 4.2)):
        c.path([(x, y), (x + 0.12, y + 0.45)], width=3.0, color=tint(WATER, 0.7))
    c.path([(6.35, 3.3), (6.6, 3.3), (6.6, 3.55), (6.35, 3.55)], closed=True, width=1.2, color="white")
    for a, b in (((2.4, 3.5), (4.5, 4.9)), ((2.4, 3.3), (4.5, 2.1)), ((6.6, 3.55), (8.8, 5.6)), ((6.6, 3.3), (8.8, 1.4))):
        c.segment(a, b, width=0.6, dash="dashed", color="muted", layer=BACK)
    x0, x1, low, top = 8.8, 13.0, 3.5 - PORE * CM / 2, 3.5 + PORE * CM / 2
    c.path([(x0, 1.4), (x1, 1.4), (x1, 5.6), (x0, 5.6)], closed=True, width=0.8, fill=tint(DARK, 0.45))
    c.path([(x0, low), (x1, low), (x1, top), (x0, top)], closed=True, width=0.8, fill=tint(WATER, 0.85))
    for k in range(4):
        x = x0 + 0.55 + 1.0 * k
        for y, s in ((low, 1), (top, -1)):
            if (k, s) in ((3, -1), (3, 1)):
                continue
            wet_ion(c, x, y + s * ION * CM / 2, -1, r=0.17, coat=ION * CM / 2)
            plus(c, x, y - s * 0.25)
    wet_ion(c, x0 + 3.65, 3.5, 1, r=0.12, coat=ION * CM / 2)
    for x, y in ((9.1, 1.8), (10.6, 1.75), (12.3, 1.85), (9.7, 5.3), (11.4, 5.25), (12.6, 5.2)):
        electron(c, x, y)
    c.segment((13.15, low), (13.15, top), width=0.9, arrow="<->")
    c.text((1.95, 1.0), STRUT + "a grain, 10 µm")
    c.text((5.9, 1.0), STRUT + "a piece, 50 nm")
    c.text((10.9, 1.0), STRUT + "one pore, 2 nm wide")
