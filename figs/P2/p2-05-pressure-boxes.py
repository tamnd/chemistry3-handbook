"""P2, Chapter 5, fig:far-pressure-boxes. Brown gas at rest, just after the volume was halved, and at rest again."""

import math
import random

from _p2_05 import SHAPES

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

W, H, R_MOL = 12.0, 13.0, 0.25
SCENES = ((13, 6, H, "at rest"), (13, 6, H / 2, "pushed"), (14, 4, H / 2, "at rest again"))
assert {2 * a + b for a, b, _h, _w in SCENES} == {32}


def places(n, h, seed):
    """n points in the box that keep their distance: random points pushed apart (a fixed seed)."""
    rnd = random.Random(seed)
    m, d = 1.0, 0.93 * math.sqrt((W - 1.4) * (h - 1.4) / n)
    pts = [[rnd.uniform(m, W - m), rnd.uniform(m, h - m)] for _ in range(n)]
    for _ in range(400):
        for i, a in enumerate(pts):
            for b in pts[:i]:
                x, y = a[0] - b[0], a[1] - b[1]
                r = math.hypot(x, y) or 1e-6
                if r < d:
                    k = 0.25 * (d - r) / r
                    a[0] += k * x
                    a[1] += k * y
                    b[0] -= k * x
                    b[1] -= k * y
        for a in pts:
            a[0], a[1] = min(max(a[0], m), W - m), min(max(a[1], m), h - m)
    assert min(math.dist(a, b) for i, a in enumerate(pts) for b in pts[:i]) > 1.35
    rnd.shuffle(pts)
    return pts, rnd


@figure("p2-05-pressure-boxes", size=(FULL, 2.6), panels=3, kind="particles",
        alt="Three cylinders with a piston. In the first, 13 pairs N2O4 and 6 single NO2. In the second the piston has halved the "
            "room, with the same 13 pairs and 6 single molecules closer together. In the third, at the same volume, 14 pairs and 4 "
            "single molecules.")
def pressure_boxes(*panels):
    for i, (c, (pairs, singles, h, words)) in enumerate(zip(panels, SCENES, strict=True)):
        c.view(-0.8, W + 0.8, -0.4, H + 1.4)
        c.path([(0, H + 1.1), (0, 0), (W, 0), (W, H + 1.1)], width=1.0)
        c.path([(0.05, h + 0.1), (W - 0.05, h + 0.1), (W - 0.05, h + 0.6), (0.05, h + 0.6)], closed=True, color="ink", width=0.8, fill="#D6DBE1")
        c.segment((W / 2, h + 0.6), (W / 2, H + 1.4), width=2.2)
        pts, rnd = places(pairs + singles, h, 5 + i)
        for k, p in enumerate(pts):
            f = "N2O4" if k < pairs else "NO2"
            ch.molecule(c, tuple(p), f, r=R_MOL, turn=rnd.uniform(0, 360), **({"shapes": SHAPES} if f == "N2O4" else {}))
        c.caption = f"{words}: {pairs} and {singles}"
