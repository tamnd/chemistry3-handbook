"""A1, Chapter 1, fig:qst-heap. A poured heap, cut open: large grains at the foot, small ones near the middle. A model."""

import math

from _a1 import ANALYTE, STRUT, page
from _a1_01 import EDGE, pack

from chb.figlib import FULL, figure

BIG, SMALL, X0, FOOT, H, HALF = 0.17, 0.075, 5.2, 0.5, 3.5, 5.0
SPOTS = ((X0, 2.75, "from the top"), (X0 + 0.55, 1.1, "from the middle"), (X0 + 3.9, 0.98, "from the foot"))


def inside(x, y, r):
    return y - r >= FOOT and (y + 1.25 * r - FOOT) / H + abs(x - X0) / HALF <= 1


def step(t, a, b):
    t = min(1.0, max(0.0, (t - a) / (b - a)))
    return t * t * (3 - 2 * t)


def like(x, y, r):
    """The large grains stay far out, the small ones near the middle. At the top lies what was poured last, still mixed."""
    if y > FOOT + 0.52 * H:
        return 0.02 if r == BIG else 0.5
    far = step(abs(x - X0) / HALF, 0.33, 0.72)
    return far if r == BIG else max(0, 1 - 1.15 * far)


GRAINS = pack([BIG] * 150 + [SMALL] * 900, inside, (X0 - HALF, FOOT, X0 + HALF, FOOT + H), 7, tries=700000, like=like)


def share(x0, y0, r0=0.62):
    """The part of the area of the grains in a scoop that is in large grains."""
    held = [r for x, y, r in GRAINS if math.hypot(x - x0, y - y0) < r0]
    return sum(r * r for r in held if r == BIG) / sum(r * r for r in held)


SHARES = [share(x, y) for x, y, _ in SPOTS]
assert SHARES[2] > 0.8 and SHARES[1] < 0.35 and 0.2 < SHARES[0] < 0.8, SHARES


@figure("a1-01-heap-in-layers", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="A heap of grains, cut open. Large yellow grains lie at the two feet, small dark ones in the middle. Three rings show scoops from the top, from the "
            "middle and from the foot, and bars beside them show how much of each scoop is large grains: least in the middle, nearly all at the foot.")
def heap(c):
    page(c, FULL, 1.95)
    c.segment((0.1, FOOT), (10.3, FOOT), color="ink", width=1.2)
    for x, y, r in GRAINS:
        c.circle((x, y), r, n=14 if r == BIG else 8, fill="#EBD48E" if r == BIG else "#8A6A3A", color=EDGE if r == BIG else None, width=0.4)
    c.arrow((X0, 4.85), (X0, 4.2), color="muted", width=1.4)
    for k, ((x, y, name), s) in enumerate(zip(SPOTS, SHARES, strict=True)):
        c.circle((x, y), 0.62, n=50, color=ANALYTE, width=1.8)
        c.circle((x, y), 0.2, n=30, fill="white", color=ANALYTE, width=0.8)
        c.text((x, y), STRUT + str(k + 1), color=ANALYTE)
        yy = 3.75 - 1.15 * k
        c.text((10.55, yy + 0.36), STRUT + f"{k + 1} {name}", pos="right")
        c.polygon([(10.65, yy - 0.3), (13.25, yy - 0.3), (13.25, yy), (10.65, yy)], fill="#8A6A3A", color=None)
        c.polygon([(10.65, yy - 0.3), (10.65 + 2.6 * s, yy - 0.3), (10.65 + 2.6 * s, yy), (10.65, yy)], fill="#EBD48E", color=EDGE, width=0.5)
    c.text((11.95, 0.55), STRUT + "yellow: large grains", color="mutedtext")
