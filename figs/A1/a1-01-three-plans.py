"""A1, Chapter 1, fig:qst-plans. Nine samples in one field by chance, by a grid and by layers. A fixed start gives the places."""

import numpy as np
from _a1 import ANALYTE, STRUT, page

from chb.figlib import FULL, figure

SIDE, CORNER = 3.9, (0.4, 0.25)          # the corner is 0.4 of the width and 0.25 of the height: one tenth of the field
assert abs(CORNER[0] * CORNER[1] - 0.1) < 1e-12


def dark(p):
    return p[0] > 1 - CORNER[0] and p[1] > 1 - CORNER[1]


def draw(rng, n, ok, apart=0.13):
    out = []
    while len(out) < n:
        p = tuple(rng.uniform(0.04, 0.96, 2))
        if ok(p) and all(np.hypot(p[0] - q[0], p[1] - q[1]) > apart for q in out):
            out.append(p)
    return out


RNG = np.random.default_rng(1)
CHANCE = draw(RNG, 9, lambda p: True, 0.05)
GRID = [((i + 0.5) / 3, (j + 0.5) / 3) for i in range(3) for j in range(3)]
RNG = np.random.default_rng(4)
LAYERS = draw(RNG, 3, lambda p: p[0] > 0.65 and p[1] > 0.8, 0.12) + draw(RNG, 6, lambda p: p[0] < 0.55 or p[1] < 0.7, 0.24)
assert not any(map(dark, CHANCE)) and sum(map(dark, GRID)) == 1 and sum(map(dark, LAYERS)) == 3


@figure("a1-01-three-plans", size=(FULL, 1.95), aspect="auto", kind="map",
        alt="The same square field three times, with a dark part in one corner and nine crosses. By chance: the crosses lie anywhere, some close together, and none is "
            "in the dark corner. By a grid: three rows of three, and one is in the corner. By layers: three crosses in the corner and six in the rest.")
def plans(c):
    page(c, FULL, 1.95)
    for k, (name, spots) in enumerate((("by chance", CHANCE), ("by a grid", GRID), ("by layers", LAYERS))):
        x0, y0 = 0.15 + 4.63 * k, 0.75

        def at(p, x0=x0, y0=y0):
            return x0 + SIDE * p[0], y0 + SIDE * p[1]

        c.polygon([at((0, 0)), at((1, 0)), at((1, 1)), at((0, 1))], fill="#E9E3CF", color="#7A6A3A", width=1.0)
        a, b = 1 - CORNER[0], 1 - CORNER[1]
        c.polygon([at((a, b)), at((1, b)), at((1, 1)), at((a, 1))], fill="#B79A6B", color="#7A6A3A" if k == 2 else None, width=1.0)
        if k == 1:
            for t in (1 / 3, 2 / 3):
                c.segment(at((t, 0)), at((t, 1)), color="white", width=0.9)
                c.segment(at((0, t)), at((1, t)), color="white", width=0.9)
        for p in spots:
            x, y = at(p)
            c.circle((x, y), 0.13, n=24, fill=ANALYTE, color="white", width=0.8)
        c.text((x0 + SIDE / 2, 0.35), STRUT + name)
