"""A1, Chapter 9, fig:grv-slow-or-fast. One pour, some portions, slow drops: many small crystals or few large ones, with the same total area."""

import numpy as np
from _a1_09 import ANALYTE, STRUT, W, box, head, page

from chb.figlib import FULL, figure

H = 2.75
CASES = (("one pour", 64, 0.2), ("some portions", 16, 0.4), ("slow drops", 4, 0.8))
AREA = [n * a * a for _, n, a in CASES]
assert max(AREA) - min(AREA) < 1e-9


@figure("a1-09-slow-or-fast", size=(FULL, H), aspect="auto", kind="particles",
        alt="Three glasses seen from the side. After one pour 64 tiny crystals. After some portions 16 middle ones. After slow drops 4 large ones. The total area of the crystals is the same in "
            "all three.")
def speeds(c):
    page(c, FULL, H)
    s = W / 3
    head(c, [(i + 0.5) * s for i in range(3)], 6.6, [k[0] for k in CASES])
    for i, (_, n, a) in enumerate(CASES):
        x = (i + 0.5) * s
        box(c, x - 1.95, 1.0, x + 1.95, 4.75, fill="#EFF6FF")
        r = a / 2 ** 0.5
        for u, v in places(n, r, x - 1.85, 1.1, x + 1.85, 4.65, 20 + i):
            c.polygon([(u - a / 2, v - a / 2), (u + a / 2, v - a / 2), (u + a / 2, v + a / 2), (u - a / 2, v + a / 2)], fill="white", color="#475569", width=0.9)
        if i == 0:
            c.polygon([(x - 0.32, 6.15), (x + 0.32, 6.15), (x + 0.32, 5.35), (x + 0.6, 5.35), (x, 4.9), (x - 0.6, 5.35), (x - 0.32, 5.35)], fill=ANALYTE, color=None)
        for k in range(3 if i == 1 else 5 if i == 2 else 0):
            y = 5.95 - (0.42 if i == 1 else 0.24) * k
            c.circle((x, y), 0.17 if i == 1 else 0.075, n=24, fill=ANALYTE, color=None)
        c.text((x, 0.5), STRUT + f"{n} crystals", color="mutedtext")


def places(n, r, x0, y0, x1, y1, seed):
    """Middles of n squares that do not touch: a grid, shaken a little."""
    k = round(n ** 0.5)
    rng, dx, dy = np.random.default_rng(seed), (x1 - x0) / k, (y1 - y0) / k
    jx, jy = max(0.0, dx / 2 - r) * 0.9, max(0.0, dy / 2 - r) * 0.9
    return [(x0 + (i + 0.5) * dx + rng.uniform(-jx, jx), y0 + (j + 0.5) * dy + rng.uniform(-jy, jy)) for i in range(k) for j in range(k)]
