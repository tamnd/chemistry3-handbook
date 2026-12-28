"""E3, Chapter 10: drops with a skin, crowds of drops that do not overlap, drops that are pressed flat, crystals in a drop of fat.

A drop of oil is a yellow disc. Its skin is a red line on its border, and a drop without a line has no skin. Places come from a fixed seed.
"""

import math
import random

from _e3 import AIR, FAT, FAT_LIGHT, FILL, GREY, INK, INVENTED, PROTEIN, SUGAR, WATER, page, tint, words, zigzag
from _e3_04 import DARK, PALE, WRONG, cross, folded_plain, glass, mask, spline
from _e3_plot import BACK, COMPUTED, FINE, FULL, Plot, card, figure, lines, np, way
from _e3_plot import FILL as PLATE

SEA = tint(WATER, 0.78)
MAYO = "#FEF3C7"
OIL = "#FBE28A"
DOUGH, WALL = "#F3E3C3", "#D9B87F"
ICE = tint(WATER, 0.62)
SYRUP = tint(SUGAR, 0.8)


def oil(c, x, y, r, skin=1.0, turn=0.0, fill=FAT_LIGHT, edge=FAT, color=PROTEIN, width=1.8, pieces=1):
    """A drop with its skin: `skin` is the share of the border that is covered, in so many pieces."""
    c.circle((x, y), r, n=48, color=edge, fill=fill, width=0.7)
    if skin >= 1:
        c.circle((x, y), r, n=48, color=color, width=width)
    elif skin > 0:
        for k in range(pieces):
            a = turn + 360 * k / pieces
            c.arc((x, y), r, a, a + 360 * skin / pieces, n=24, color=color, width=width)


def heads_on(c, x, y, r, n, inside=False, size=0.07, long=0.2, color=FAT, fill="white"):
    """Molecules with a head and a tail around a drop. The heads look out, or into the drop with inside=True."""
    s = -1 if inside else 1
    for k in range(n):
        a = 2 * math.pi * k / n
        u, v = math.cos(a), math.sin(a)
        c.segment((x + (r - s * long) * u, y + (r - s * long) * v), (x + (r + s * 0.02) * u, y + (r + s * 0.02) * v), color=color, width=1.0)
        c.circle((x + (r + s * size) * u, y + (r + s * size) * v), size, n=16, color=color, fill=fill, width=0.8)


def crowd(box, sizes, gap=0.05, seed=1, tries=60000):
    """Places (x, y, r) for discs of the given radii in a box. No two are nearer than `gap`, and none sticks out."""
    rng = random.Random(seed)
    x0, y0, x1, y1 = box
    out = []
    for r in sorted(sizes, reverse=True):
        for _ in range(tries):
            x, y = rng.uniform(x0 + r + gap, x1 - r - gap), rng.uniform(y0 + r + gap, y1 - r - gap)
            if all(math.hypot(x - u, y - v) > r + s + gap for u, v, s in out):
                out.append((x, y, r))
                break
        else:
            raise ValueError(f"no room for a disc of {r} after {len(out)}")
    return out


def touching(box, sizes, seed=1, steps=1400):
    """Discs that are pushed apart until they hardly overlap, so that they touch each other from wall to wall."""
    rng = np.random.default_rng(seed)
    x0, y0, x1, y1 = box
    r = np.asarray(sizes, float)
    p = np.column_stack([rng.uniform(x0 + r, x1 - r), rng.uniform(y0 + r, y1 - r)])
    for _ in range(steps):
        d = p[:, None] - p[None]
        far = np.hypot(d[..., 0], d[..., 1]) + np.eye(len(r)) * 9
        over = np.clip(r[:, None] + r[None] - far, 0, None)
        p = p + 0.5 * (d / far[..., None] * over[..., None]).sum(1)
        p[:, 0], p[:, 1] = np.clip(p[:, 0], x0 + r, x1 - r), np.clip(p[:, 1], y0 + r, y1 - r)
    return [(float(a), float(b), float(s)) for (a, b), s in zip(p, r, strict=True)], float(over.max())


def cells(box, places, film):
    """The rooms around the places (Voronoi), each smaller by half a film on every side. A list of polygons."""
    x0, y0, x1, y1 = box
    out = []
    for i, (x, y) in enumerate(places):
        poly = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
        for j, (u, v) in enumerate(places):
            if i == j:
                continue
            d = math.hypot(u - x, v - y)
            nx, ny = (u - x) / d, (v - y) / d
            poly = clip(poly, nx, ny, nx * (x + u) / 2 + ny * (y + v) / 2 - film / 2)
        out.append(poly)
    return out


def clip(poly, nx, ny, most):
    """The part of the polygon with nx x + ny y <= most."""
    out = []
    for p, q in zip(poly, poly[1:] + poly[:1], strict=True):
        a, b = nx * p[0] + ny * p[1] - most, nx * q[0] + ny * q[1] - most
        if a <= 0:
            out.append(p)
        if a * b < 0:
            t = a / (a - b)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def soft(poly, k=0.28):
    """The polygon with round corners: each corner is cut off by a small curve."""
    out = []
    n = len(poly)
    for i in range(n):
        a, b, d = poly[i - 1], poly[i], poly[(i + 1) % n]
        p = tuple(b[m] + k * (a[m] - b[m]) for m in (0, 1))
        q = tuple(b[m] + k * (d[m] - b[m]) for m in (0, 1))
        out += [tuple((1 - t) ** 2 * p[m] + 2 * t * (1 - t) * b[m] + t * t * q[m] for m in (0, 1)) for t in np.linspace(0, 1, 7)]
    return out


def area(poly):
    return 0.5 * abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1], strict=True)))


def middle(poly):
    """The centre of mass of a polygon."""
    a = u = v = 0.0
    for p, q in zip(poly, poly[1:] + poly[:1], strict=True):
        w = p[0] * q[1] - q[0] * p[1]
        a, u, v = a + w, u + w * (p[0] + q[0]), v + w * (p[1] + q[1])
    return u / (3 * a), v / (3 * a)


def spread(box, n, seed=1, rounds=60):
    """n places that lie about equally far from each other (each one goes to the middle of its room, again and again)."""
    rng = random.Random(seed)
    x0, y0, x1, y1 = box
    p = [(rng.uniform(x0, x1), rng.uniform(y0, y1)) for _ in range(n)]
    for _ in range(rounds):
        p = [middle(q) for q in cells(box, p, 0.0)]
    return p


def sea(c, box, fill=SEA, color=GREY, width=0.9):
    """The liquid outside, as a box."""
    x0, y0, x1, y1 = box
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, layer=PLATE)


def rim(c, box, color=GREY, width=0.9):
    x0, y0, x1, y1 = box
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color=color, width=width)


def fat_drop(c, x, y, r, turn=0.0, crystals=4, out=0.45, width=1.6):
    """A drop of milk fat in the cold: straight crystals in it, and one of them sticks out."""
    c.circle((x, y), r, n=32, color=PROTEIN, fill=FAT_LIGHT, width=1.1)
    for k in range(crystals):
        a = turn + math.pi * k / crystals
        u, v = math.cos(a), math.sin(a)
        far = r * (1 + out) if k == 0 else 0.72 * r
        off = 0.22 * r * (k % 3 - 1)
        c.segment((x - 0.62 * r * u - off * v, y - 0.62 * r * v + off * u), (x + far * u - off * v, y + far * v + off * u), color="#713F12", width=width)


__all__ = ["AIR", "BACK", "COMPUTED", "DARK", "DOUGH", "FAT", "FAT_LIGHT", "FILL", "FINE", "FULL", "GREY", "ICE", "INK", "INVENTED", "MAYO", "OIL", "PALE", "PLATE", "PROTEIN", "Plot", "SEA", "SUGAR", "SYRUP", "WALL",
           "WATER", "WRONG", "area", "card", "cells", "clip", "cross", "crowd", "fat_drop", "figure", "folded_plain", "glass", "heads_on", "lines", "mask", "math", "np", "oil", "page", "random", "rim", "sea", "soft", "spline",
           "spread", "tint", "touching", "way", "words", "zigzag"]
