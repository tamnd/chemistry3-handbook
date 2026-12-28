"""M2, Chapter 1, fig:cub-break. A box of salt breaks into boxes, and a bead of glass into pieces with curved sides."""

import math

import numpy as np
from _m2_01 import FULL, GREY, body, page, panels, salt_grain, tint, words
from chb.figlib import figure

SEA = "#0EA5E9"


def shard(c, at, pts, k=0.8):
    """A piece with curved sides through the points (x, y, bend)."""
    out = []
    for i, (x, y, b) in enumerate(pts):
        u, v = pts[(i + 1) % len(pts)][:2]
        d = np.array([u - x, v - y])
        side = np.array([-d[1], d[0]])
        for t in np.linspace(0, 1, 13)[:-1]:
            out.append(np.array(at) + np.array([x, y]) + t * d + b * 4 * t * (1 - t) * side)
    c.polygon(out, fill=tint(SEA, k), color="#0369A1", width=1.0)


@figure("m2-01-a-break-along-a-plane", size=(FULL, 1.9), kind="drawing",
        alt="Left: a box of salt and an arrow to four smaller boxes with flat faces. Right: a round bead of glass and an arrow to four pieces with curved edges, all different.")
def f(c):
    page(c, FULL, 1.9)
    a, b = panels(c, (0.05, 6.75, 13.45), 0.1, 4.2, ("salt", "glass"))
    body(c, (a - 1.95, 2.3), salt_grain(1.3, 1.1, 1.0, 0.0), 1.15, 25, 35, colour="#E8ECF2")
    for x, y, p, q, h in ((0.75, 3.05, 0.65, 0.55, 1.0), (2.1, 3.1, 0.65, 0.55, 0.5), (0.8, 1.45, 1.3, 0.55, 0.5), (2.35, 1.5, 0.65, 0.55, 0.5)):
        body(c, (a + x, y), salt_grain(p, q, h, 0.0), 1.05, 25, 35, colour="#E8ECF2")
    c.circle((b - 1.95, 2.3), 0.95, fill=tint(SEA, 0.8), color="#0369A1", width=1.0)
    c.arc((b - 1.95, 2.3), 0.68, 110, 165, color="white", width=2.4)
    shard(c, (b + 0.55, 2.55), [(0, 0, -0.22), (1.0, 0.1, 0.15), (0.45, 1.05, -0.12)])
    shard(c, (b + 1.95, 2.75), [(0, 0, 0.2), (0.85, -0.25, -0.25), (0.95, 0.85, 0.2), (0.2, 0.75, -0.1)])
    shard(c, (b + 0.6, 0.95), [(0, 0, 0.12), (1.15, 0.15, -0.3), (0.35, 0.95, -0.2)])
    shard(c, (b + 2.1, 1.1), [(0, 0, -0.25), (0.6, -0.3, 0.2), (0.95, 0.45, 0.25), (0.3, 0.95, 0.18)])
    for m in (a, b):
        c.arrow((m - 0.65, 2.3), (m + 0.3, 2.3), width=1.6)
    words(c, a, 0.42, "flat faces, corners of 90°", GREY)
    words(c, b, 0.42, "curved faces, any corner", GREY)
    assert math.isclose(1.3 * 1.1 * 1.0, 2 * 0.65 * 0.55 * 1.0 + 1.3 * 0.55 * 0.5 * 2, abs_tol=1e-9)
