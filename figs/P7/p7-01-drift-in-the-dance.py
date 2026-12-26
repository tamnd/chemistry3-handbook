"""P7, Chapter 1, fig:mob-drift-in-the-dance. Twelve simulated random walks, without a field and with one."""

import math
import random

from _p7 import CATION, STRUT, page

from chb.figlib import FULL, MARK, figure

STEPS, WALKERS, SEED = 120, 12, 5


def walks(right):
    """Each step has the length 1 and one of four directions. The odds of right against left are right to 1 - right."""
    rnd = random.Random(SEED)
    out = []
    for _ in range(WALKERS):
        x = y = 0
        way = [(0, 0)]
        for _ in range(STEPS):
            if rnd.random() < 0.5:
                y += 1 if rnd.random() < 0.5 else -1
            else:
                x += 1 if rnd.random() < right else -1
            way.append((x, y))
        out.append(way)
    return out


def middle(paths):
    return sum(w[-1][0] for w in paths) / WALKERS, sum(w[-1][1] for w in paths) / WALKERS


FREE, DRIVEN = walks(0.5), walks(0.6)
EXPECTED = STEPS / 2 * 0.2
SPREAD = math.sqrt(STEPS / 2 / WALKERS)          # of the mean place, along one axis
assert abs(middle(FREE)[0]) < 2 * SPREAD and abs(middle(DRIVEN)[0] - EXPECTED) < 2 * SPREAD


@figure("p7-01-drift-in-the-dance", size=(FULL, 2.45), kind="particles",
        alt="Two boxes with twelve crooked paths each, all from one point in the middle. Left, without a field, the ends lie "
            "around the start and their mean is near it. Right, with a field to the right, the paths are as crooked, but their "
            "mean end lies to the right of the start.")
def dance(c):
    page(c, FULL, 2.45)
    k = 0.125
    for x0, paths, words in ((0.15, FREE, "simulated, no field"), (6.95, DRIVEN, "simulated, a field to the right")):
        x1, y0, y1 = x0 + 6.35, 0.9, 5.95
        ox, oy = x0 + 2.75, y0 + 1.75
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color="light", width=0.7)
        for w in paths:
            pts = [(ox + k * x, oy + k * y) for x, y in w]
            assert all(x0 < p[0] < x1 and y0 < p[1] < y1 for p in pts), words
            c.path(pts, color="muted", width=0.4)
        for w in paths:
            c.circle((ox + k * w[-1][0], oy + k * w[-1][1]), 0.09, color=CATION, width=0.5, fill=CATION, layer=MARK)
        c.circle((ox, oy), 0.12, width=1.0, fill="white", layer=MARK)
        mx, my = middle(paths)
        px, py = ox + k * mx, oy + k * my
        for a, b in (((-0.2, -0.2), (0.2, 0.2)), ((-0.2, 0.2), (0.2, -0.2))):
            c.segment((px + a[0], py + a[1]), (px + b[0], py + b[1]), width=1.8, layer=MARK)
        c.text(((x0 + x1) / 2, 0.45), STRUT + words)
