"""Shared by the figures of P8: the page in centimetres, the colours of the volume, and the small things that come back in each
chapter: water with its edge, a molecule, a bond, a stack of balls.

Water is blue with a dark blue edge, oil is yellow, the head of a soap is red and its tail is yellow, grains are grey, attraction
is blue and repulsion is orange, and seats on a solid are green (docs/plan/volumes/P8.md, section 1). A word stands beside each
colour, so that a figure reads in grey too.
"""

import math
import random

from chb.figlib import BACK, FILL, MAIN, MARK, tint

WATER, EDGE = "#1F6FB8", "#174F86"
OIL, OILEDGE = "#E3B341", "#946200"
HEAD, TAIL = "#BE123C", "#B7791F"
GRAIN, GREY = "#8A929C", "#6B7280"
ATTRACT, REPEL = "#1D4ED8", "#C2410C"
SEAT = "#15803D"
GLASS = "#8AA4B0"
METAL = "#57606B"
STRUT = r"\strut "


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def body(c, pts, colour=WATER, edge=EDGE, k=0.75, width=1.3, layer=FILL):
    """A piece of liquid: a light fill and a dark edge."""
    c.path(pts, closed=True, color=edge, width=width, fill=tint(colour, k), layer=layer)


def ball(c, x, y, r, colour=WATER, k=0.72, width=0.6, layer=MARK, edge=None):
    """One molecule."""
    c.circle((x, y), r, color=edge or colour, width=width, fill=tint(colour, k) if k else colour, layer=layer)


def shaded(c, x, y, r, colour, dark, steps=7):
    """A ball with light from the upper left."""
    c.circle((x, y), r, color=dark, width=0.9, fill=tint(colour, 0.25), layer=MAIN)
    for i in range(1, steps + 1):
        t = i / steps
        c.circle((x - 0.32 * r * t, y + 0.32 * r * t), r * (0.97 - 0.86 * t), color=None, fill=tint(colour, 0.25 + 0.6 * t),
                 layer=MAIN)


def row(nx, ny, s, x0, y0, wobble=0.0, seed=1):
    """Places of molecules in rows, each row shifted by half a step. Row 0 is the lowest. Gives {(i, j): (x, y)}."""
    rnd = random.Random(seed)
    return {(i, j): (x0 + s * (i + 0.5 * (j % 2)) + rnd.uniform(-wobble, wobble),
                     y0 + s * math.sqrt(3) / 2 * j + rnd.uniform(-wobble, wobble)) for j in range(ny) for i in range(nx)}


def around(i, j):
    """The six places next to the place (i, j) of `row`."""
    k = 0 if j % 2 else -1
    return [(i - 1, j), (i + 1, j), (i + k, j + 1), (i + k + 1, j + 1), (i + k, j - 1), (i + k + 1, j - 1)]


def smooth(pts, n=14):
    """A smooth line through the points (Catmull and Rom)."""
    p = [pts[0], *pts, pts[-1]]
    out = []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False):
        for k in range(n):
            t = k / n
            out.append(tuple(0.5 * (2 * b[q] + (d[q] - a[q]) * t + (2 * a[q] - 5 * b[q] + 4 * d[q] - e[q]) * t * t
                                    + (3 * b[q] - a[q] - 3 * d[q] + e[q]) * t ** 3) for q in (0, 1)))
    return [*out, tuple(pts[-1])]


def both(profile, x, y, k=1.0):
    """The outline of a round body from its right half: profile is a list of (r, z), from one end of the axis to the other."""
    return [(x + k * r, y + k * z) for r, z in profile] + [(x - k * r, y + k * z) for r, z in reversed(profile)]


def dot(c, p, colour="ink", r=0.07):
    c.circle(p, r, color=colour, width=0.5, fill=colour, layer=MARK)


def stack(c, x, y, s, keep, colour, letters=None, r=None, n=(3, 3, 3), depth=(0.42, 0.3)):
    """A stack of balls in rows, seen from the front, the right and above. keep(i, j, k) says whether a ball is there and
    colour(i, j, k) gives its colour and how light it is. i goes right, j up, k back."""
    r = r or 0.5 * s
    for k in reversed(range(n[2])):
        for j in range(n[1]):
            for i in range(n[0]):
                if not keep(i, j, k):
                    continue
                q = (x + s * i + depth[0] * s * k, y + s * j + depth[1] * s * k)
                ink, light = colour(i, j, k)
                c.circle(q, r, color="ink", width=0.5, fill=tint(ink, light), layer=MAIN)
                if letters and (i, j, k) in letters:
                    c.text(q, letters[i, j, k])


__all__ = ["ATTRACT", "BACK", "EDGE", "FILL", "GLASS", "GRAIN", "GREY", "HEAD", "MAIN", "MARK", "METAL", "OIL", "OILEDGE", "REPEL", "SEAT",
           "STRUT", "TAIL", "WATER", "around", "ball", "body", "both", "dot", "page", "row", "shaded", "smooth", "stack", "tint"]
