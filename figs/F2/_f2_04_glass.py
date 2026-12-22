"""Shared by the figures of F2, Sections 4.3 to 4.6: water in a tube with its curve, an eye, and the scale on the glass.

Lengths are in millimetres of the real glass unless a program says something else.
"""

import math

from _f2_04 import STEEL, WATER

from chb.figlib import tint

ACROSS = {"jug": 100.0, "cylinder 100 mL": 28.0, "cylinder 25 mL": 15.0, "burette 50 mL": 11.5}      # inside, in mm


def area(d):
    """The cross section of a round tube, in mm2."""
    return math.pi * d * d / 4


def curve(r, y, rise=3.0, k=2.7, n=48, side=1):
    """The surface in a tube with the radius r and its lowest point at y: it climbs by `rise` at the wall and fades on
    the length k (2.7 mm for water). side=-1 bends it down, as at a wall of wax. A drawing, not a solution."""
    z0 = math.cosh(r / k) - 1
    return [(x, y + side * rise * (math.cosh(x / k) - 1) / z0) for x in [r * (2 * i / n - 1) for i in range(n + 1)]]


def tube(c, x, r, y0, y1, level=None, rise=3.0, colour=WATER, k=0.72, closed=False, width=1.1, light=False):
    """A piece of a tube from y0 to y1, in section, with water up to `level`."""
    if level is not None:
        top = [(x + a, b) for a, b in curve(r, level, rise)]
        c.path([(x - r, y0), *top, (x + r, y0)], closed=True, color=None, fill=tint(colour, k))
        c.path(top, color=colour, width=1.2)
    pts = [(x - r, y1), (x - r, y0), (x + r, y0), (x + r, y1)]
    if closed:
        c.path(pts, width=width)
    else:
        c.segment(pts[0], pts[1], width=width)
        c.segment(pts[2], pts[3], width=width)


def eye(c, p, angle=0, size=1.0):
    """An eye at p that looks in the direction `angle`."""
    a = math.radians(angle)

    def at(u, v):
        return (p[0] + size * (u * math.cos(a) - v * math.sin(a)), p[1] + size * (u * math.sin(a) + v * math.cos(a)))
    n = 12
    up = [(-1 + 2 * i / n, 0.52 * math.sin(math.pi * i / n)) for i in range(n + 1)]
    c.path([at(*q) for q in up] + [at(u, -v) for u, v in reversed(up)], closed=True, fill="white", width=0.9)
    c.circle(at(0.25, 0), 0.38 * size, fill=tint(STEEL, 0.2), width=0.6)


def ticks(c, x, r, marks, side=-1):
    """Marks on the wall: (height, length, words)."""
    for y, n, words in marks:
        c.segment((x + side * r, y), (x + side * (r - n), y), width=0.8)
        if words:
            c.text((x + side * r, y), words, pos="left" if side < 0 else "right", gap=4)
