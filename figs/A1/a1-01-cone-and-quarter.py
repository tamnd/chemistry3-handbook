"""A1, Chapter 1, fig:qst-quarter. Coning and quartering: a cone, a cake, four quarters, and the two that stay."""

import math

from _a1 import STRUT, cross, page
from _a1_01 import EDGE, pack

from chb.figlib import FULL, figure

BIG, SMALL, R = 0.1, 0.05, 1.42


def like(x, y, r):
    far = math.hypot(x, y) / R
    return max(0, far - 0.55) ** 2 if r == BIG else max(0.02, 1 - far ** 2)


CAKE = pack([BIG] * 64 + [SMALL] * 430, lambda x, y, r: math.hypot(x, y) + r <= R, (-R, -R, R, R), 3, tries=300000, like=like)
CONE = pack([BIG] * 34 + [SMALL] * 420, lambda x, y, r: y - r >= 0 and y + 1.3 * r <= 1.9 * (1 - abs(x) / 1.5), (-1.5, 0, 1.5, 1.9), 4, tries=300000,
            like=lambda x, y, r: like(x * 0.95, 0, r) if y < 1.0 else 0.25 if r == BIG else 0.5)
PARTS = [sum(r == BIG and x * a > 0 and y * b > 0 for x, y, r in CAKE) for a, b in ((1, 1), (-1, 1), (-1, -1), (1, -1))]


def put(c, x0, y0, grains):
    for x, y, r in grains:
        c.circle((x0 + x, y0 + y), r, n=12 if r == BIG else 8, fill="#EBD48E" if r == BIG else "#8A6A3A", color=EDGE if r == BIG else None, width=0.35)


@figure("a1-01-cone-and-quarter", size=(FULL, 1.95), aspect="auto", kind="drawing",
        alt="Four steps. A cone of large and small grains from the side, with the large ones at its foot. The cake from above, a disc with the large grains at the "
            "edge. The cake with a cross that cuts it into four quarters. Two opposite quarters are left, and two are empty and marked with a cross.")
def quarter(c):
    page(c, FULL, 1.95)
    put(c, 1.65, 1.15, CONE)
    c.segment((0.1, 1.13), (3.2, 1.13), color="ink", width=1.2)
    c.arrow((1.65, 4.3), (1.65, 3.25), color="muted", width=1.4)
    for k, x0 in enumerate((5.2, 8.5, 11.85)):
        y0 = 2.55
        kept = [g for g in CAKE if k < 2 or g[0] * g[1] < 0]
        if k < 2:
            c.circle((x0, y0), R + 0.05, n=70, fill="#F7F0DC", color="muted", width=0.7)
            put(c, x0, y0, kept)
        else:
            for a in (0, 2):
                q = [(x0, y0)] + [(x0 + (R + 0.05) * math.cos(t), y0 + (R + 0.05) * math.sin(t)) for t in [(a + i / 20) * math.pi / 2 for i in range(21)]]
                c.path(q, color="muted", width=0.7, closed=True, dash="dashed")
                m = (a + 0.5) * math.pi / 2
                cross(c, x0 + 0.75 * math.cos(m), y0 + 0.75 * math.sin(m), 0.16)
            put(c, x0, y0, kept)
        if k == 1:
            c.segment((x0 - 1.65, y0), (x0 + 1.65, y0), color="#1D4ED8", width=1.8)
            c.segment((x0, y0 - 1.65), (x0, y0 + 1.65), color="#1D4ED8", width=1.8)
    for x, t in ((1.65, "a cone"), (5.2, "a cake, from above"), (8.5, "four quarters"), (11.85, "two stay")):
        c.text((x, 0.35), STRUT + t)
