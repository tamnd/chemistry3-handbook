"""E1, Chapter 6, fig:pan-loose. A dense oxide keeps oxygen out, crumbs of rust with water between them do not."""

import math
import random

from _e1 import WATER, page
from _e1_06 import CHROME, IRON, OXYGEN, RUST, oxygen, quad, tint

from chb.figlib import FILL, FULL, MARK, figure


@figure("e1-06-rust-does-not-stop", size=(FULL, 2.2), kind="drawing",
        alt="Two cuts through metal. Left a closed purple layer lies on grey metal, and the arrows of three molecules of oxygen end on it. "
            "Right a thick heap of brown crumbs lies on iron with water between them. The arrows of the oxygen go between the crumbs down to the "
            "iron, which is eaten away there.")
def loose(c):
    page(c, FULL, 2.2)
    quad(c, 0.2, 0.55, 6.2, 1.9, color=IRON, fill=tint(IRON, 0.6), width=0.8, layer=FILL)
    quad(c, 0.2, 1.9, 6.2, 2.25, color=CHROME, fill=tint(CHROME, 0.5), width=0.8, layer=FILL)
    for x in (1.2, 3.2, 5.2):
        oxygen(c, (x, 3.75), 40)
        c.arrow((x, 3.45), (x, 2.35), color=OXYGEN, width=1.2)
        c.segment((x - 0.2, 2.3), (x + 0.2, 2.3), color=OXYGEN, width=1.8)
    c.text((3.2, 1.2), "metal", pos="center")
    c.text((3.2, 2.075), "dense oxide", pos="center")
    x0, x1 = 7.2, 13.2
    floor = [(x0 + (x1 - x0) * k / 60, 1.45 - 0.24 * abs(math.sin(4.2 * k / 60 * math.pi + 0.3)) - 0.05 * math.sin(1.3 * k)) for k in range(61)]
    c.path([(x0, 0.55), *floor, (x1, 0.55)], closed=True, color=IRON, fill=tint(IRON, 0.6), width=0.8, layer=FILL)
    c.path([*floor, (x1, 3.15), (x0, 3.15)], closed=True, color=None, fill=tint(WATER, 0.75), layer=FILL)
    rng, balls = random.Random(8), []
    for _ in range(6000):
        r = rng.uniform(0.13, 0.36)
        p = (rng.uniform(x0 + r, x1 - r), rng.uniform(1.36 + r, 3.45 - r))
        if all(math.hypot(p[0] - q[0], p[1] - q[1]) > r + s + 0.05 for q, s in balls):
            balls.append((p, r))
    for p, r in balls:
        k = [rng.uniform(0.82, 1.05) for _ in range(9)]
        c.path([(p[0] + r * k[i] * math.cos(2 * math.pi * i / 9), p[1] + r * k[i] * math.sin(2 * math.pi * i / 9)) for i in range(9)], closed=True, color=RUST,
               fill=tint(RUST, 0.45), width=0.6, layer=FILL)

    def way(x, seed):
        """A way down between the crumbs: at each height the place nearest to the last one that is not in a crumb."""
        pts, y, turn = [], 3.55, random.Random(seed)
        while y > 1.35:
            near = [x + d * 0.03 for d in range(-22, 23)]
            free = [u for u in near if x0 + 0.1 < u < x1 - 0.1 and all(math.hypot(u - p[0], y - p[1]) > r for p, r in balls)]
            x = min(free or [x], key=lambda u: abs(u - x) + 0.01 * turn.random())
            pts.append((x, y))
            y -= 0.07
        return pts

    for x, seed in ((8.3, 1), (10.2, 2), (12.2, 5)):
        pts = way(x, seed)
        oxygen(c, (pts[0][0], 3.85), 20)
        c.path(pts[:-2], color=OXYGEN, width=1.3, layer=MARK)
        c.arrow(pts[-3], (pts[-1][0], pts[-1][1] - 0.05), color=OXYGEN, width=1.3)
    c.text((10.2, 0.85), "iron", pos="center")
    c.text((3.2, 5.1), "a skin", pos="center")
    c.text((10.2, 5.1), "a wet sponge", pos="center")
    c.text((3.2, 4.4), "oxygen", pos="center")
    c.text((10.2, 4.4), "oxygen", pos="center")
    c.text((3.2, 0.2), "the reaction stops", pos="center")
    c.text((10.2, 0.2), "the reaction goes on", pos="center")
