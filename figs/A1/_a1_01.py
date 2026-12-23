"""Shared by the figures of A1, Chapter 1: grains, scoops, a sack, a head with shoulders, and the triangle of two scatters.

The grains that carry the analyte are blue, all others are the colour of maize. The places of grains come from a fixed start, so
that a picture stays the same.
"""

import math

import numpy as np
from _a1 import ANALYTE, MATRIX, STRUT, page, tint

W = 13.46                                # the width of a page across the text, in centimetres
GRAIN, EDGE = "#F2DFA6", "#9A7B2E"
SAMP, METH, SUM = "#1D4ED8", "#B45309", "#374151"


def grain(c, x, y, r, bad=False, n=20):
    """One grain. A bad one is blue and has a dark edge, so that it shows in grey too."""
    c.circle((x, y), r, n=n, fill=ANALYTE if bad else GRAIN, color="#0B1F5C" if bad else EDGE, width=0.7 if bad else 0.45)


def places(n, inside, box, apart, seed, tries=400000):
    """n points in the box (x0, y0, x1, y1) where inside(x, y) holds, each at least `apart` from the others."""
    rng, out = np.random.default_rng(seed), []
    for _ in range(tries):
        x, y = rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3])
        if inside(x, y) and all((x - a) ** 2 + (y - b) ** 2 >= apart ** 2 for a, b in out):
            out.append((x, y))
            if len(out) == n:
                return out
    raise ValueError(f"only {len(out)} of {n} grains found a place")


def pack(radii, inside, box, seed, gap=0.01, tries=60000, like=None):
    """Places for grains with these radii, the first ones first: (x, y, r) without an overlap, where inside(x, y, r) holds. like(x, y, r)
    is the chance from 0 to 1 that a grain with the radius r stays at (x, y). Grains without a place are left out."""
    rng, xs, ys, rs = np.random.default_rng(seed), np.empty(0), np.empty(0), np.empty(0)
    for r in radii:
        for _ in range(tries // max(len(radii), 1)):
            x, y = rng.uniform(box[0], box[2]), rng.uniform(box[1], box[3])
            if not inside(x, y, r) or (like and rng.random() > like(x, y, r)):
                continue
            if xs.size == 0 or np.all((xs - x) ** 2 + (ys - y) ** 2 >= (rs + r + gap) ** 2):
                xs, ys, rs = np.append(xs, x), np.append(ys, y), np.append(rs, r)
                break
    return list(zip(xs.tolist(), ys.tolist(), rs.tolist(), strict=True))


def disc(x0, y0, r):
    """The test for a point in a disc, for `places`, and the box around the disc."""
    return (lambda x, y: math.hypot(x - x0, y - y0) <= r), (x0 - r, y0 - r, x0 + r, y0 + r)


def sack(c, x, y, w=1.6, h=2.0, fill="#E7D3AE"):
    """A standing sack with its foot at y and its middle at x."""
    way = [(-0.42, 0), (0.42, 0), (0.5, 0.12), (0.47, 0.6), (0.3, 0.86), (0.36, 1.0), (-0.36, 1.0), (-0.3, 0.86), (-0.47, 0.6), (-0.5, 0.12)]
    c.polygon([(x + w * a, y + h * b) for a, b in way], fill=fill, color="#7A5B22", width=1.0)
    c.segment((x - 0.3 * w, y + 0.86 * h), (x + 0.3 * w, y + 0.86 * h), color="#7A5B22", width=1.2)


def person(c, x, y, h=1.5, colour=MATRIX):
    """A head with shoulders; the lower edge is at y."""
    s = h / 1.5
    t = np.linspace(0, math.pi, 24)
    c.polygon([(x + 0.55 * s * math.cos(a), y + 0.72 * s * math.sin(a)) for a in t], fill=tint(colour, 0.55), color=colour, width=0.9)
    c.circle((x, y + 1.08 * s), 0.36 * s, n=30, fill=tint(colour, 0.75), color=colour, width=0.9)


def triangle(c, x, y, a, b, k, names=("", "", ""), flat=SAMP, stand=METH, total=SUM, square=True):
    """The scatter a of the sampling lies flat from (x, y), the scatter b of the method stands at its end, the long side is the sum.
    k is the length of one unit in centimetres."""
    p, q, r = (x, y), (x + k * a, y), (x + k * a, y + k * b)
    c.polygon([p, q, r], fill=tint(total, 0.92), color=None)
    c.segment(p, r, color=total, width=1.6)
    c.segment(p, q, color=flat, width=2.6)
    c.segment(q, r, color=stand, width=2.6)
    if square and min(a, b) * k > 0.4:
        c.path([(q[0] - 0.18, y), (q[0] - 0.18, y + 0.18), (q[0], y + 0.18)], color="muted", width=0.6)
    if names[0]:
        c.text(((p[0] + q[0]) / 2, y - 0.08), STRUT + names[0], pos="below", color=flat)
    if names[1]:
        c.text((q[0] + 0.05, y + k * b / 2), STRUT + names[1], pos="right", color=stand)
    if names[2]:
        m = (0.45 * (p[0] + r[0]) + 0.1 * p[0], y + 0.45 * k * b)
        c.text(m, STRUT + names[2], pos="above left", color=total)


WARM, COLD, MUD = "#A9D3E8", "#5F93B5", "#B9A27E"
SHORE = [(0.9, 1.2), (0.35, 2.3), (0.7, 3.6), (1.9, 4.35), (3.4, 4.2), (4.7, 4.5), (5.7, 3.7), (5.95, 2.4), (5.2, 1.3), (3.8, 0.95), (2.3, 0.75)]
MAP, CUT = (0.1, 0.75), (7.05, 0.75)       # the lower left corners of the map and of the cut
BED = [(0, 3.55), (0.35, 3.2), (1.1, 2.75), (1.9, 1.5), (2.8, 0.55), (3.6, 0.6), (4.4, 1.75), (5.1, 2.7), (5.8, 3.2), (6.2, 3.55)]
SURFACE, LAYER = 3.35, 2.1                 # the heights of the water and of the line between warm and cold


def bed(x):
    """The height of the ground at x in the cut."""
    return float(np.interp(x, [p[0] for p in BED], [p[1] for p in BED]))


def ring(points, steps=12):
    """A smooth closed line through the points (Catmull and Rom)."""
    p, out = [np.array(q) for q in points], []
    for k in range(len(p)):
        a, b, e, f = p[k - 1], p[k], p[(k + 1) % len(p)], p[(k + 2) % len(p)]
        out += [tuple((b + 0.5 * t * (e - a) + t * t * (a - 2.5 * b + 2 * e - 0.5 * f) + 0.5 * t ** 3 * (3 * b - a - 3 * e + f)).tolist()) for t in np.arange(steps) / steps]
    return out


def lake(c, dots=()):
    """The lake of the problems, from above and cut open. dots are (map or cut, x, y, colour, letter)."""
    x0, y0 = MAP
    c.polygon([(x0, y0), (x0 + 6.3, y0), (x0 + 6.3, y0 + 4.8), (x0, y0 + 4.8)], fill="#E3EBCF", color=None)
    c.polygon([(x0 + a, y0 + b) for a, b in ring(SHORE)], fill=WARM, color="#2F6787", width=1.2)
    c.circle((x0 + 3.05, y0 + 2.35), 0.75, n=50, fill=COLD, color=None)
    c.path([(x0, y0 + 3.05), (x0 + 0.3, y0 + 2.8), (x0 + 0.55, y0 + 2.75)], color="#2F6787", width=3.0, smooth=True)
    c.path([(x0 + 1.9, y0 + 0.62), (x0 + 2.9, y0 + 0.68), (x0 + 3.8, y0 + 0.86)], color="#E8C66A", width=5.5, smooth=True)
    for i in range(9):
        a, b = x0 + 5.3 + 0.13 * (i % 4), y0 + 2.45 + 0.17 * i
        c.segment((a, b - 0.12), (a + 0.03, b + 0.16), color="#3F6B2E", width=1.3)
    c.segment((x0 + 0.05, y0 + 2.35), (x0 + 6.25, y0 + 2.35), color="muted", width=0.7, dash="dashed")
    for p, t in (((0.55, 4.3), "brook"), ((2.9, 0.28), "beach"), ((5.8, 4.5), "reeds"), ((3.05, 2.75), "deep")):
        c.text((x0 + p[0], y0 + p[1]), STRUT + t)
    u0, v0 = CUT
    wet = [(x, max(bed(x), 0)) for x in np.linspace(0.2, 6.0, 120) if bed(x) < SURFACE]
    c.polygon([(u0 + wet[0][0], v0 + SURFACE)] + [(u0 + x, v0 + y) for x, y in wet] + [(u0 + wet[-1][0], v0 + SURFACE)], fill=WARM, color=None)
    low = [(x, y) for x, y in wet if y < LAYER]
    c.polygon([(u0 + low[0][0], v0 + LAYER)] + [(u0 + x, v0 + y) for x, y in low] + [(u0 + low[-1][0], v0 + LAYER)], fill=COLD, color=None)
    c.polygon([(u0, v0)] + [(u0 + x, v0 + y) for x, y in BED] + [(u0 + 6.2, v0)], fill=MUD, color="#6B5836", width=0.9)
    c.segment((u0 + 0.2, v0 + SURFACE), (u0 + 5.95, v0 + SURFACE), color="#2F6787", width=1.2)
    c.arrow((u0 + 0.02, v0 + 4.05), (u0 + 0.5, v0 + 3.45), color="#2F6787", width=1.4)
    c.text((u0 + 0.1, v0 + 4.3), STRUT + "brook", pos="right")
    for i in range(5):
        c.segment((u0 + 5.35 + 0.12 * i, v0 + 3.0 + 0.04 * i), (u0 + 5.38 + 0.12 * i, v0 + 3.85), color="#3F6B2E", width=1.3)
    c.text((u0 + 5.55, v0 + 4.3), STRUT + "reeds")
    if not dots:
        c.text((u0 + 3.15, v0 + 2.7), STRUT + "warm water")
        c.text((u0 + 3.15, v0 + 1.45), STRUT + "cold", color="white")
    c.text((x0 + 3.1, 0.35), STRUT + "from above", color="mutedtext")
    c.text((u0 + 3.1, 0.35), STRUT + "cut along the dashed line", color="mutedtext")


__all__ = ["bed", "lake", "ANALYTE", "EDGE", "GRAIN", "METH", "SAMP", "STRUT", "SUM", "W", "disc", "grain", "pack", "page", "person", "places", "sack", "tint", "triangle"]
