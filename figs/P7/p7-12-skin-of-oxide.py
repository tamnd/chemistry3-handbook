"""P7, Chapter 12, fig:pou-skin-of-oxide. A metal, a thin solid and water, with atoms drawn by chance."""

import math
import random

from _p7 import CATION, METAL, STRUT, WATER, page, tint

from chb.figlib import BACK, FULL, MARK, figure

O = "#DC2626"


@figure("p7-12-skin-of-oxide", size=(FULL, 2.5), kind="particles",
        alt="From left to right: rows of metal atoms, a thin layer in which small metal ions and larger oxide ions lie close together, and water. One metal ion in the layer has a long bent way "
            "to the water. A bracket under the layer says a few nanometres.")
def skin(c):
    page(c, FULL, 2.5)
    y0, y1, a, b, r = 1.35, 6.1, 4.6, 8.4, 0.3
    chance = random.Random(12)
    for k in range(7):
        for j in range(7):
            c.circle((0.6 + 0.62 * j, y0 + 0.33 + 0.665 * k), r, width=0.5, fill=tint(METAL, 0.5), layer=BACK)
    c.path([(a + 0.1, y0), (b, y0), (b, y1), (a + 0.1, y1)], closed=True, color=None, fill=tint("#B45309", 0.86), layer=BACK)
    c.path([(b, y0), (13.1, y0), (13.1, y1), (b, y1)], closed=True, color=None, fill=tint(WATER, 0.86), layer=BACK)
    way = [(a + 0.45, 3.62), (5.75, 4.3), (6.55, 3.55), (7.35, 4.2), (8.15, 3.7), (9.2, 3.7)]
    done = []
    for k in range(4000):
        big = k < 2000
        q = 0.24 if big else 0.13
        x, y = chance.uniform(a + 0.1 + q, b - q), chance.uniform(y0 + q, y1 - q)
        if min(math.hypot(x - p[0] - t * (r1[0] - p[0]) / 9, y - p[1] - t * (r1[1] - p[1]) / 9) for p, r1 in zip(way, way[1:], strict=False) for t in range(10)) < q + 0.07:
            continue
        near = min(((x - u) ** 2 + (y - v) ** 2) ** 0.5 - q - s for u, v, s in done) if done else 9
        if near > 0.02 and sum(1 for d in done if d[2] == q) < (52 if big else 40):
            done.append((x, y, q))
            c.circle((x, y), q, width=0.5, fill=tint(O, 0.55) if big else tint(CATION, 0.1), layer=BACK)
    assert sum(1 for d in done if d[2] > 0.2) > 30 and sum(1 for d in done if d[2] < 0.2) > 20
    c.path(way[:-1], width=1.2, color="ink", layer=MARK, dash="dashed")
    c.arrow(way[-2], way[-1], width=1.2, layer=MARK)
    c.circle(way[0], 0.16, width=0.9, fill=CATION, layer=MARK)
    c.text((9.3, 3.7), STRUT + "one ion gets out", pos="right", gap=2)
    c.arrow((5.4, 1.05), (a + 0.1, 1.05), width=0.8)
    c.arrow((7.6, 1.05), (b, 1.05), width=0.8)
    for x, t in ((2.4, "metal"), (6.55, "a few nm"), (10.9, "water")):
        c.text((x, 1.05 if x == 6.55 else 0.9), STRUT + t)
    c.circle((3.1, 0.35), 0.16, width=0.5, fill=tint(O, 0.55))
    c.text((3.3, 0.35), STRUT + "oxide ion", pos="right", gap=2)
    c.circle((7.6, 0.35), 0.12, width=0.5, fill=tint(CATION, 0.1))
    c.text((7.75, 0.35), STRUT + "metal ion", pos="right", gap=2)
