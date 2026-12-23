"""Shared by the figures of A1, Chapter 2: sand with a film of water, a funnel with its paper, cups, ions, and arrows between steps.

Salt water is blue, and the blue gets paler with the share of the salt that is left. The shapes of the grains come from a fixed
start, so that a picture stays the same.
"""

import math

import numpy as np
from _a1 import ANALYTE, GREY, MATRIX, PRODUCT, STRUT, TITRANT, WRONG, page, tint

W = 13.46                                # the width of a page across the text, in centimetres
SAND, EDGE = "#F2DFA6", "#9A7B2E"
WALL, PAPER = "#4B5563", "#A8A29E"
WATER = "#E3EEFB"


def brine(s):
    """The colour of salt water with the share s (0 to 1) of its first strength."""
    return tint(ANALYTE, 0.93 - 0.48 * s)


def round_way(way, n=5):
    """A smooth closed line through the points."""
    p, out = [np.array(q, float) for q in way], []
    for i in range(len(p)):
        a, b, d, e = p[i - 1], p[i], p[(i + 1) % len(p)], p[(i + 2) % len(p)]
        out += [tuple(b + (d - a) * s / 2 + (2 * a - 5 * b + 4 * d - e) * s * s / 2 + (3 * b - a - 3 * d + e) * s ** 3 / 2) for s in (k / n for k in range(n))]
    return out


def grain(c, x, y, r, rng, fill=SAND, edge=EDGE, width=0.6):
    """One grain with an uneven edge."""
    n = 9
    a0 = rng.uniform(0, 2 * math.pi)
    way = [(x + r * k * math.cos(a0 + 2 * math.pi * i / n), y + r * k * math.sin(a0 + 2 * math.pi * i / n))
           for i, k in enumerate(rng.uniform(0.84, 1.0, n))]
    c.polygon(round_way(way, 6 if r > 0.4 else 3), color=edge, width=width, fill=fill)


def bed(c, inside, box, r, seed, fill=SAND):
    """Grains of about the radius r close together in the box (x0, y0, x1, y1), where inside(x, y) holds. The film is drawn before."""
    rng, out = np.random.default_rng(seed), []
    dx, dy = 2.02 * r, 1.76 * r
    for j in range(int((box[3] - box[1]) / dy) + 2):
        for i in range(int((box[2] - box[0]) / dx) + 2):
            x, y = box[0] + (i + 0.5 * (j % 2)) * dx, box[1] + j * dy
            if inside(x, y):
                out.append((x, y))
                grain(c, x + rng.uniform(-0.05, 0.05) * r, y + rng.uniform(-0.05, 0.05) * r, r * rng.uniform(0.9, 1.0), rng, fill)
    return out


def funnel(c, x, y, h=1.9, half=1.25, sand=0.75, film=None, seed=1, r=0.105, above=None):
    """A funnel with its paper; the tip of the cone is at (x, y). sand is the filled part of the height. film is the strength of the salt
    water between the grains, None for dry sand. above is a colour for liquid that stands over the sand."""
    k = half / h
    c.path([(x - half, y + h), (x - 0.13, y + 0.05), (x - 0.13, y - 0.62), (x + 0.13, y - 0.5), (x + 0.13, y + 0.05), (x + half, y + h)], color=WALL, width=1.3, fill="white")
    top = y + 0.14 + sand * (h - 0.14)
    rows = math.floor((top - 0.71 * r - y - 0.2) / (1.76 * r))
    wet = y + 0.2 + rows * 1.76 * r + 0.75 * r                      # the film ends at the grains of the highest row
    a = [(x, y + 0.14), (x + k * (wet - y - 0.14), wet), (x - k * (wet - y - 0.14), wet)]
    if above:
        t = y + 0.14 + min(1, sand + 0.22) * (h - 0.14)
        c.polygon([(x, y + 0.14), (x + k * (t - y - 0.14), t), (x - k * (t - y - 0.14), t)], fill=above, color=None)
    c.polygon(a, fill="white" if film is None else brine(film), color=None)
    bed(c, lambda u, v: v - r > y + 0.14 and v + 0.7 * r < top and abs(u - x) < k * (v - y - 0.14) - 0.85 * r, (x - half, y + 0.2, x + half, top), r, seed)
    c.path([(x - half * 0.97, y + h), (x, y + 0.13), (x + half * 0.97, y + h)], color=PAPER, width=1.8)


def cup(c, x, y, w=1.7, h=1.35, level=0.0, colour=WATER, wall=WALL, lean=0.88):
    """An open cup with the middle of its floor at (x, y), filled to the part `level` of its height."""
    b, t = lean * w / 2, w / 2
    if level > 0:
        s = b + (t - b) * level
        c.polygon([(x - b, y), (x + b, y), (x + s, y + level * h), (x - s, y + level * h)], fill=colour, color=None)
        c.segment((x - s, y + level * h), (x + s, y + level * h), color=ANALYTE, width=0.7)
    c.path([(x - t, y + h), (x - b, y), (x + b, y), (x + t, y + h)], color=wall, width=1.4)


def ion(c, x, y, sign, colour=ANALYTE, r=0.13):
    """An ion as a small ball with its sign."""
    c.circle((x, y), r, n=24, fill=tint(colour, 0.35), color=colour, width=0.7)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color="white", width=1.1)
    if sign == "+":
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color="white", width=1.1)


def dot(c, x, y, r=0.1, colour=ANALYTE, ring=False):
    """One unit of the analyte: a full dot for the native one, a ring for the added one."""
    c.circle((x, y), r, n=24, fill="white" if ring else colour, color=TITRANT if ring else "#0B1F5C", width=1.7 if ring else 0.6)


def lines(c, x, y, rows, pos="center", color="ink", step=0.43):
    """Words in several lines, with the middle of the block at the height y."""
    for i, t in enumerate(rows):
        c.text((x, y + step * ((len(rows) - 1) / 2 - i)), STRUT + t, pos=pos, color=color)


def box(c, x0, y0, x1, y1, fill="white", color="muted", width=0.9, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=color, width=width, **kw)


def cross_small(c, x, y, r=0.07, colour=WRONG, width=1.0):
    """A small cross on a thing that has been lost."""
    c.segment((x - r, y - r), (x + r, y + r), color=colour, width=width)
    c.segment((x - r, y + r), (x + r, y - r), color=colour, width=width)


def go(c, p, q, color="muted", width=1.6, **kw):
    """An arrow from step to step."""
    c.arrow(p, q, color=color, width=width, **kw)


__all__ = ["ANALYTE", "EDGE", "GREY", "MATRIX", "PAPER", "PRODUCT", "SAND", "STRUT", "TITRANT", "W", "WALL", "WATER", "WRONG", "bed", "box", "brine", "cross_small",
           "cup", "dot", "funnel", "go", "grain", "ion", "lines", "page", "round_way", "tint"]
