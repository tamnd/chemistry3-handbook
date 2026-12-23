"""O1, Chapter 12, fig:rad-opening. Two rubber bands under a lens: the one from the drawer and the one from the window sill."""

import math

import numpy as np
from _o1_12 import WARM, page, tint, words

from chb.figlib import FULL, figure

H = 2.75


def band(c, x, y, r, cracks, seed):
    """A piece of a band seen through a lens at (x, y). cracks are (place, depth, width, from the upper edge)."""
    rng = np.random.default_rng(seed)
    half = 0.95
    xs = np.linspace(-math.sqrt(r ** 2 - half ** 2), math.sqrt(r ** 2 - half ** 2), 200)
    up, low = np.full(200, half), np.full(200, -half)
    for p, depth, width, top in cracks:
        cut = np.maximum(0, 1 - np.abs(xs - p) / width) * depth
        cut = np.where(cut > 0, cut + rng.normal(0, 0.015, 200), 0)
        if top:
            up -= cut
        else:
            low += cut
    a = np.radians(np.linspace(math.degrees(math.asin(half / r)), -math.degrees(math.asin(half / r)), 30))
    right = [(x + r * math.cos(t), y + r * math.sin(t)) for t in a]
    left = [(x - r * math.cos(t), y - r * math.sin(t)) for t in a]
    pts = [(x + u, y + v) for u, v in zip(xs, up)] + right + [(x + u, y + v) for u, v in zip(xs[::-1], low[::-1])] + left
    c.circle((x, y), r, fill="#F4F6F8", color=None)
    c.polygon(pts, fill=tint(WARM, 0.35), color="#8A5A12", width=0.7)
    for v in (-0.55, -0.1, 0.4):
        if not cracks:
            c.segment((x - 1.6, y + v), (x + 1.6, y + v), color=tint(WARM, 0.12), width=0.7)
    if cracks:
        for u in np.arange(-1.65, 1.7, 0.3):
            deep = max((d for p, d, w, _ in cracks if abs(u - p) < w + 0.08), default=0)
            if not deep:                                 # fine lines that do not yet reach through
                for top in (1, -1):
                    v, n = rng.uniform(0.25, 0.55), rng.uniform(-0.05, 0.05)
                    c.path([(x + u, y + top * half), (x + u + n, y + top * (half - v / 2)), (x + u, y + top * (half - v))], color="#6B430A", width=0.7)
    c.circle((x, y), r, color="ink", width=2.2)
    c.segment((x + r * 0.72, y - r * 0.72), (x + r * 1.3, y - r * 1.3), color="ink", width=5)


@figure("o1-12-opening-two-bands", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two lenses. Under the left lens, a piece of a rubber band from the drawer with smooth edges. Under the right lens, a piece "
            "of its twin from the window sill, with deep and shallow cracks across it. Below, the left band is a whole loop, and "
            "the right one is broken: one open piece.")
def opening(c):
    page(c, FULL, H)
    band(c, 3.3, 4.35, 2.05, [], 1)
    band(c, 9.7, 4.35, 2.05, [(-1.15, 0.95, 0.16, True), (-0.55, 0.45, 0.1, False), (-0.2, 1.35, 0.2, True), (0.42, 0.7, 0.13, False),
                              (0.75, 0.6, 0.11, True), (1.25, 1.0, 0.16, False)], 4)
    t = np.linspace(0, 2 * math.pi, 120)
    c.path([(3.3 + 1.5 * math.cos(u), 1.15 + 0.38 * math.sin(u) + 0.08 * math.sin(3 * u)) for u in t], color=WARM, width=3.2)
    t = np.linspace(0, 1, 90)
    c.path([(7.7 + 4.0 * u, 1.15 + 0.3 * math.sin(7.5 * u + 0.6) * (1 - 0.4 * u)) for u in t], color=WARM, width=3.2)
    words(c, 3.3, 0.3, "from the drawer")
    words(c, 9.7, 0.3, "from the window sill")
