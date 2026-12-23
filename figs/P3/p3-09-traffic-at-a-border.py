"""P3, Chapter 9, fig:ice-traffic. Water and its vapour in balance: as many molecules leave as arrive."""

import random

from _p3_09 import ICE, POOL, STEAM, WATER, page, rect, water, words

from chb.figlib import FULL, figure


@figure("p3-09-traffic-at-a-border", size=(FULL, 2.8), aspect="auto", kind="particles",
        alt="A closed box. The lower part is crowded with water molecules, the upper part has a few. Four molecules above the surface have arrows down into the liquid, and four have arrows up out of it.")
def traffic(c):
    page(c, FULL, 2.8)
    x0, x1, y0, ys, y1 = 0.3, 9.6, 0.3, 2.9, 6.8
    rect(c, x0, y0, x1, ys, POOL, None)
    rng = random.Random(8)
    done = []
    for _ in range(20000):
        x, y = rng.uniform(x0 + 0.3, x1 - 0.3), rng.uniform(y0 + 0.28, ys - 0.22)
        if all((x - u) ** 2 + (y - v) ** 2 > 0.5 ** 2 for u, v in done):
            done.append((x, y))
            water(c, x, y, 0.17, rng.uniform(0, 360))
    c.segment((x0, ys), (x1, ys), color=WATER, width=1.2)
    down = [(1.3, 3.9), (3.6, 3.8), (5.9, 4.0), (8.2, 3.85)]
    up = [(2.4, 3.55), (4.8, 3.6), (7.0, 3.5), (9.1, 3.6)]
    assert len(down) == len(up)
    for x, y in down:
        water(c, x, y, 0.17, rng.uniform(0, 360))
        c.arrow((x, y - 0.35), (x, ys + 0.03), color=ICE, width=1.5)
    for x, y in up:
        water(c, x, y + 0.75, 0.17, rng.uniform(0, 360))
        c.arrow((x, ys + 0.1), (x, y + 0.4), color=STEAM, width=1.5)
    for x, y in ((1.7, 5.9), (3.3, 5.2), (5.6, 5.9), (8.0, 5.4)):
        water(c, x, y, 0.17, rng.uniform(0, 360))
    rect(c, x0, y0, x1, y1, None, "ink", 1.6)
    words(c, 9.95, 6.2, "vapour", STEAM, pos="right")
    words(c, 9.95, 5.72, "0.0317 bar at 25 °C", "mutedtext", pos="right")
    words(c, 9.95, 4.45, "4 leave", STEAM, pos="right")
    words(c, 9.95, 3.95, "4 arrive", ICE, pos="right")
    words(c, 9.95, 2.9, "the level stays", pos="right")
    words(c, 9.95, 1.5, "liquid", WATER, pos="right")
    words(c, 9.95, 0.6, "not to scale", "mutedtext", pos="right")
