"""E1, Chapter 8, fig:lau-dirt-away. Grains of dirt with chains of polycarboxylate round them, over cotton with a weak minus charge."""

import math

from _e1 import page, sign, tint, water
from _e1_08 import STRUT

from chb.figlib import FILL, FULL, figure

MINUS, DIRT, COTTON = "#1D4ED8", "#57534E", "#6B7280"


@figure("e1-08-dirt-stays-away", size=(FULL, 2.3), kind="particles",
        alt="Three grains of dirt in water, each with a chain wound round it that carries minus charges. The cotton fibre below has a few minus charges of its "
            "own. Arrows show that the grains and the cotton push each other away.")
def away(c):
    page(c, FULL, 2.3)
    water(c, 0.1, 0.1, 10.2, 5.7, skin=False)
    c.path([(0.1, 0.25), (10.2, 0.25), (10.2, 1.15), (0.1, 1.15)], closed=True, color=COTTON, width=0.9, fill=tint(COTTON, 0.8), layer=FILL)
    for k in range(6):
        p = (1.0 + 1.65 * k, 1.15)
        c.circle(p, 0.15, fill=MINUS, color="white", width=0.4)
        sign(c, p, 0.08, -1)
    grains = ((2.0, 3.75, 0.62, 8), (5.2, 4.1, 0.75, 9), (8.3, 3.7, 0.6, 8))
    for x, y, r, n in grains:
        c.circle((x, y), r, color=DIRT, width=1.0, fill=tint(DIRT, 0.45))
        ring = []
        for a in range(0, 331, 5):
            q = r + 0.17 + 0.09 * math.sin(math.radians(a * n))
            ring.append((x + q * math.cos(math.radians(a + 20)), y + q * math.sin(math.radians(a + 20))))
        c.path(ring, color=MINUS, width=1.2)
        for k in range(n):
            t = math.radians(20 + 330 * (k + 0.5) / n)
            p = (x + (r + 0.24) * math.cos(t), y + (r + 0.24) * math.sin(t))
            c.circle(p, 0.13, fill=MINUS, color="white", width=0.4)
            sign(c, p, 0.07, -1)
    for a, b in (((3.35, 3.9), (3.85, 3.95)), ((6.9, 3.98), (6.45, 4.0))):
        c.arrow(((a[0] + b[0]) / 2, a[1]), a, color="#BE123C", width=1.3)
        c.arrow(((a[0] + b[0]) / 2, a[1]), b, color="#BE123C", width=1.3)
    for x in (2.0, 5.2, 8.3):
        c.arrow((x, 1.6), (x, 2.5), color="#BE123C", width=1.3)
    c.text((5.15, 0.68), STRUT + "cotton")
    for (x, y), t in (((10.4, 4.15), "dirt with its chain"), ((10.4, 2.05), "equal charges push"), ((10.4, 1.63), "each other away")):
        c.text((x, y), STRUT + t, pos="right", gap=0, color="ink" if y > 3 else "#BE123C")
    c.segment((9.25, 3.95), (10.35, 4.12), color="muted", width=0.6)
