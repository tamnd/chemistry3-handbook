"""Grains, borders, pores and phases in a flat cut, for the figures of M3.

    seeds = starts(40, 6.0, 4.0, seed=3)                  40 starts in a box of 6 by 4, always the same for the same seed
    polys = cells(seeds, 6.0, 4.0)                        the grain of each start: all that lies nearer to it than to any other
    grains(c, polys, 1.0, 1.0, fill=lambda i: "#ddd")     the grains with their borders, the box beginning at (1, 1) on the page
    rows(c, polys[3], 1.0, 1.0, 25, 0.12)                 lines at 25 degrees in one grain, for the direction of its rows of atoms
    area(polys[3]), at(seeds, x, y), cuts(seeds, y, 0, 6) the area of a grain, the grain of a point, the cuts of a line with borders

The upper part draws nothing and needs no library. The program of data/M3/grains-model has a copy of five of its functions. The borders are straight and
the cut is flat: this is a pattern and no picture of a real metal.
"""

import math
import random

SHADES = ("#D7DBE0", "#C3C9D1", "#E6E8EB", "#B3BAC4", "#CDD2D9", "#DEE1E5", "#BBC2CB")      # greys of a metal
BORDER = "#374151"


def clip(poly, a, b, c):
    """The part of a polygon with a x + b y <= c."""
    out = []
    for i, p in enumerate(poly):
        q = poly[(i + 1) % len(poly)]
        u, v = a * p[0] + b * p[1] - c, a * q[0] + b * q[1] - c
        if u <= 0:
            out.append(p)
        if u * v < 0:
            t = u / (u - v)
            out.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
    return out


def cells(seeds, w, h):
    """The Voronoi cell of each seed in the box from 0 to w and 0 to h."""
    res = []
    for i, (x, y) in enumerate(seeds):
        poly = [(0, 0), (w, 0), (w, h), (0, h)]
        for d, j in sorted((math.dist((x, y), s), j) for j, s in enumerate(seeds) if j != i):
            if not poly or d / 2 > max(math.dist((x, y), p) for p in poly):
                break
            u, v = seeds[j]
            poly = clip(poly, u - x, v - y, (u * u + v * v - x * x - y * y) / 2)
        res.append(poly)
    return res


def area(poly):
    return abs(sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1]))) / 2


def starts(n, w, h, seed, near=0.7):
    """n seeds that keep a distance: near = 1 would be nearly a regular pattern."""
    r, res, gap = random.Random(seed), [], near * math.sqrt(w * h / n)
    while len(res) < n:
        p = (r.uniform(0, w), r.uniform(0, h))
        if all(math.dist(p, s) > gap for s in res):
            res.append(p)
        else:
            gap *= 0.9995
    return res


def at(seeds, x, y):
    """The number of the grain in which a point lies."""
    return min(range(len(seeds)), key=lambda i: (seeds[i][0] - x) ** 2 + (seeds[i][1] - y) ** 2)


def cuts(seeds, y, x0, x1, n=4000):
    """The places where the level line at the height y goes from one grain into the next."""
    out, old = [], at(seeds, x0, y)
    for k in range(1, n + 1):
        x = x0 + (x1 - x0) * k / n
        new = at(seeds, x, y)
        if new != old:
            out.append(x)
            old = new
    return out


def middle(poly):
    """The centre of the area of a polygon."""
    a = sum(p[0] * q[1] - q[0] * p[1] for p, q in zip(poly, poly[1:] + poly[:1])) / 2
    return tuple(sum((p[i] + q[i]) * (p[0] * q[1] - q[0] * p[1]) for p, q in zip(poly, poly[1:] + poly[:1])) / (6 * a) for i in (0, 1))


def shrink(poly, by):
    """The polygon without a layer of the width by at each side. It has to bulge outwards everywhere."""
    x, y = middle(poly)
    out = poly
    for p, q in zip(poly, poly[1:] + poly[:1]):
        u, v = q[1] - p[1], p[0] - q[0]
        s = math.hypot(u, v)
        if s < 1e-9:
            continue
        if u * (x - p[0]) + v * (y - p[1]) > 0:
            u, v = -u, -v
        out = clip(out, u / s, v / s, (u * p[0] + v * p[1]) / s - by)
    return out


def strokes(poly, angle, gap):
    """Pieces of parallel lines at an angle in degrees inside a polygon that bulges outwards."""
    ca, sa = math.cos(math.radians(angle)), math.sin(math.radians(angle))
    far = [p[1] * ca - p[0] * sa for p in poly]
    out = []
    for k in range(math.ceil(min(far) / gap), math.floor(max(far) / gap) + 1):
        h, hit = k * gap, []
        for p, q in zip(poly, poly[1:] + poly[:1]):
            u, v = p[1] * ca - p[0] * sa - h, q[1] * ca - q[0] * sa - h
            if (u <= 0) != (v <= 0):
                t = u / (u - v)
                hit.append((p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])))
        if len(hit) == 2 and math.dist(*hit) > 0.02:
            out.append(hit)
    return out


# ---------------------------------------------------------------------------------------------------- drawing on a canvas of figlib
def _move(poly, x0, y0, s):
    return [(x0 + s * x, y0 + s * y) for x, y in poly]


def grains(c, polys, x0=0.0, y0=0.0, s=1.0, fill=None, color=BORDER, width=1.0, frame=True, **kw):
    """All grains. fill gives the colour of the grain i, or None for no colour. frame draws the edge of the picture."""
    for i, p in enumerate(polys):
        f = SHADES[i % len(SHADES)] if fill is None else fill(i)
        c.path(_move(p, x0, y0, s), closed=True, color=color, width=width, fill=f, **kw)
    if frame:
        pts = [q for p in polys for q in p]
        u, v = max(p[0] for p in pts), max(p[1] for p in pts)
        c.path(_move([(0, 0), (u, 0), (u, v), (0, v)], x0, y0, s), closed=True, color="ink", width=1.4, fill=None)


def rows(c, poly, x0, y0, angle, gap, s=1.0, color="#6B7280", width=0.6, inset=0.05, **kw):
    """The rows of atoms of one grain as thin lines."""
    for a, b in strokes(shrink(poly, inset), angle, gap):
        c.segment(*_move([a, b], x0, y0, s), color=color, width=width, **kw)
