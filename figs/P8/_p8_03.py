"""Shared by the figures of P8, Chapter 3: a drop as a cap of a ball, a floor, a mark of an angle inside the liquid, hills, and the
numbers of water at 20 °C.

Water is blue with a dark blue edge, oil is yellow, grains are grey, a waxy coat is brown and a pull is orange. A word stands beside
each colour, so that a figure reads in grey too. Lengths are in centimetres on the page unless a function says millimetres.
"""

import csv
import math
import os
import random

from chb.figlib import BACK, FILL, MAIN, MARK, tint

WATER, EDGE = "#1F6FB8", "#174F86"
OIL, OILEDGE = "#E3B341", "#946200"
WAX = "#B7791F"
GRAIN, GREY = "#8A929C", "#6B7280"
PULL = "#C2410C"
LEAF = "#15803D"
GLASS = "#8AA4B0"
METAL = "#57606B"
HEAD = "#BE123C"
STRUT = r"\strut "
GAMMA, RHO, ETA, G = 72.74e-3, 998.2, 1.002e-3, 9.80665      # water at 20 °C, in SI units
HR = 2e6 * GAMMA / (RHO * G)                                 # height times radius in a clean tube, mm²
assert abs(HR - 14.86) < 0.02


def rad(a):
    return math.radians(a)


def cos(a):
    return math.cos(rad(a))


def sin(a):
    return math.sin(rad(a))


def page(c, width, height):
    """The canvas in centimetres, with the lower left corner at (0, 0). The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, 0, 2.54 * height)


def body(c, pts, colour=WATER, edge=EDGE, k=0.75, width=1.3, layer=FILL):
    """A piece of liquid: a light fill and a dark edge."""
    c.path(pts, closed=True, color=edge, width=width, fill=tint(colour, k), layer=layer)


def area(c, pts, colour, k=0.75, layer=BACK):
    """A fill without a line."""
    c.path(pts, closed=True, color=None, fill=tint(colour, k), layer=layer)


def box(c, x0, y0, x1, y1, colour, k=0.75, layer=BACK):
    area(c, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], colour, k, layer)


def cap(x, y, w, th, n=90):
    """The outline of a piece of a ball from its right rim over the top to its left rim: middle of the foot (x, y), width of the foot
    w, contact angle th in degrees."""
    r = w / (2 * sin(th))
    return [(x + r * sin(th - 2 * th * i / n), y - r * cos(th) + r * cos(th - 2 * th * i / n)) for i in range(n + 1)]


def height(w, th):
    """The height of a cap."""
    return w / 2 * math.tan(rad(th / 2))


def volume(w, th):
    """The volume of a cap."""
    r = w / (2 * sin(th))
    return math.pi * r ** 3 / 3 * (2 + cos(th)) * (1 - cos(th)) ** 2


def foot(v, th):
    """The width of the foot of a cap with the volume v."""
    return (v / volume(1, th)) ** (1 / 3)


def floor(c, x0, x1, y, colour=GLASS, depth=0.4, k=0.6, edge=METAL, width=1.4):
    """A solid from the side: a light slab with its surface at y."""
    box(c, x0, y - depth, x1, y, colour, k)
    c.segment((x0, y), (x1, y), color=edge, width=width, layer=MAIN)


def angle_in(c, p, th, side="left", r=0.55, color="ink", width=1.0, words=None, gap=0.28, out=False):
    """The mark of a contact angle at the rim p, between the floor and the surface of the liquid. side is the side of the drop on
    which the rim is. out=True marks the angle on the other side, outside of the drop."""
    a, b = (0, th) if side == "left" else (180 - th, 180)
    if out:
        a, b = (th, 180) if side == "left" else (0, 180 - th)
    c.arc(p, r, a, b, color=color, width=width, layer=MARK)
    if words:
        m = (a + b) / 2
        c.text((p[0] + (r + gap) * cos(m), p[1] + (r + gap) * sin(m)), words, color=color)


def ray(c, p, a, length, back=0.0, color="muted", width=0.7, dash="dashed"):
    """A line through p in the direction a."""
    c.segment((p[0] - back * cos(a), p[1] - back * sin(a)), (p[0] + length * cos(a), p[1] + length * sin(a)), color=color, width=width,
              dash=dash, layer=MARK)


def ball(c, x, y, r, colour=WATER, k=0.72, width=0.6, layer=MARK, edge=None):
    """One molecule or one grain."""
    c.circle((x, y), r, color=edge or colour, width=width, fill=tint(colour, k) if k else colour, layer=layer)


def dot(c, p, colour="ink", r=0.07):
    c.circle(p, r, color=colour, width=0.5, fill=colour, layer=MARK)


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


def posts(x0, step, top, high, n, wide):
    """The upper outline of n posts with round shoulders: the middle of the first is x0, the tops are at the height top."""
    out, s = [], min(0.3 * wide, 0.3 * high)
    for i in range(n):
        x = x0 + i * step
        out += [(x - wide / 2, top - high), (x - wide / 2, top - s), (x - wide / 2 + s, top), (x + wide / 2 - s, top),
                (x + wide / 2, top - s), (x + wide / 2, top - high)]
    return out


def waves(x0, x1, y, high, n, m=200):
    """The upper outline of n round hills between x0 and x1. The valleys are at y."""
    return [(x0 + (x1 - x0) * i / m, y + high / 2 * (1 - math.cos(2 * math.pi * n * i / m))) for i in range(m + 1)]


def ground(c, line, bottom, colour=GLASS, edge=METAL, k=0.6, width=1.2, layer=MAIN):
    """A solid with the upper outline `line`."""
    area(c, [*line, (line[-1][0], bottom), (line[0][0], bottom)], colour, k, FILL if layer == MAIN else layer)
    c.path(line, color=edge, width=width, layer=layer)


def tube(c, x, y0, y1, r, wall=0.12, colour=GLASS):
    """A glass tube, cut open: middle x, inner radius r."""
    for s in (-1, 1):
        a, b = x + s * r, x + s * (r + wall)
        c.path([(a, y0), (b, y0), (b, y1), (a, y1)], closed=True, color=METAL, width=0.8, fill=tint(colour, 0.55), layer=MAIN)


def bowl(x, y, r, th, n=30):
    """The surface of a liquid in a tube, from the left wall to the right one, with the angle th at the wall and the rim at y."""
    if abs(th - 90) < 0.5:
        return [(x - r, y), (x + r, y)]
    big = r / cos(th)                                     # below zero when the surface bulges
    m = y + big * sin(th)
    a = math.asin(r / abs(big))
    s = -1 if big > 0 else 1
    return [(x + abs(big) * math.sin(a * (2 * i / n - 1)), m + s * abs(big) * math.cos(a * (2 * i / n - 1))) for i in range(n + 1)]


def table(*path):
    """A CSV file of data/P8 as a list of rows."""
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    with open(os.path.join(root, "data", "P8", *path), newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


__all__ = ["BACK", "EDGE", "ETA", "FILL", "G", "GAMMA", "GLASS", "GRAIN", "GREY", "HEAD", "HR", "LEAF", "MAIN", "MARK", "METAL", "OIL",
           "OILEDGE", "PULL", "RHO", "STRUT", "WATER", "WAX", "angle_in", "area", "ball", "body", "bowl", "box", "cap", "cos", "dot", "floor",
           "foot", "ground", "height", "math", "page", "posts", "rad", "random", "ray", "sin", "smooth", "table", "tint", "tube", "volume",
           "waves"]
