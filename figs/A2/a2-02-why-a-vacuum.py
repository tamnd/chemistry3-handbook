"""A2, Chapter 2, fig:mas-vacuum. The way of an ion with air and without."""

import math
import random

from _a2_02 import FULL, GREY, MASS, STRUT, figure, page, plus


@figure("a2-02-why-a-vacuum", size=(FULL, 2.45), aspect="auto", kind="particles",
        alt="Two tubes. In the left one are many molecules of air, and the ion runs on a zigzag with many turns and does not arrive. "
            "In the right one are three molecules, and the ion runs straight to the plate at the end. Below the tubes: at normal "
            "pressure about 70 nanometres to the next hit, at 1 millipascal about 7 metres.")
def vacuum(c):
    page(c, FULL, 2.45)
    rng = random.Random(4)
    for k in range(2):
        x0 = 0.05 + 6.85 * k
        c.rounded_rect(x0, 1.55, x0 + 6.5, 5.5, 0.2, color="#64748B", width=1.8, fill="#FAFAF9")
        c.rounded_rect(x0 + 6.2, 1.85, x0 + 6.38, 5.2, 0.04, color="ink", width=0.8, fill="#CBD5E1")
    way = [(0.55, 3.5), (1.15, 4.1), (1.55, 3.1), (2.15, 3.35), (2.35, 4.45), (3.05, 4.7), (2.95, 3.75), (3.55, 3.0), (3.0, 2.35), (3.75, 2.2), (4.25, 2.95)]
    air = [(x + 0.15, y + (0.17 if y > way[max(i - 1, 0)][1] else -0.17)) for i, (x, y) in enumerate(way) if 0 < i < len(way) - 1]
    tries = 0
    while len(air) < 58 and tries < 9000:
        tries += 1
        p = (rng.uniform(0.4, 5.9), rng.uniform(1.85, 5.2))
        near = min(math.dist(p, (a[0] + (b[0] - a[0]) * t / 12, a[1] + (b[1] - a[1]) * t / 12)) for a, b in zip(way, way[1:], strict=False) for t in range(13))
        if near > 0.3 and min(math.dist(p, q) for q in air) > 0.44:
            air.append(p)
    for i, (x, y) in enumerate(air + [(8.4, 4.75), (10.6, 2.3), (11.9, 4.5)]):
        t = i * 1.3
        for s in (-1, 1):
            c.circle((x + 0.075 * s * math.cos(t), y + 0.075 * s * math.sin(t)), 0.1, n=20, color="#475569", width=0.6, fill="#CBD5E1")
    c.path(way, color=MASS, width=1.6)
    c.arrow(way[-2], way[-1], color=MASS, width=1.6)
    plus(c, 0.55, 3.5, 0.2, colour=MASS)
    c.arrow((7.6, 3.5), (13.05, 3.5), color=MASS, width=1.6)
    plus(c, 7.45, 3.5, 0.2, colour=MASS)
    c.text((3.3, 5.9), STRUT + "normal pressure")
    c.text((10.15, 5.9), STRUT + "1 mPa")
    c.text((3.3, 1.1), STRUT + "about 70 nm to the next hit")
    c.text((10.15, 1.1), STRUT + "about 7 m to the next hit")
    c.text((6.73, 0.35), STRUT + "not to scale", color="mutedtext")
