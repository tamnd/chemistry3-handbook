"""The numbers of M2 Chapter 12 and its small parts: the clock of a layer, a grain, a round pot, a block of a solid.

    clock(10e-6)                          the time in seconds for a layer of 10 micrometres, with the model value D = 1e-15 m2/s
    thick(3600)                           the thickness in metres after an hour
    grain(c, x, y, 0.6, MGO, seed=3)      a small crystal with flat sides
"""

import random

from _m2_vac import *

D = 1e-15                                              # m2/s, a model value of this chapter
HOUR, DAY, YEAR = 3600.0, 86400.0, 365.25 * 86400.0
MGO, ALO, SPI = AMBER, BLUE, TEAL                      # magnesium oxide, aluminium oxide, spinel
CELL = 421.2e-12                                       # m, the edge of the cell of magnesium oxide
SOFT = "#D5D9DE"


def clock(way, d=D):
    return way * way / (2 * d)


def thick(t, d=D):
    return math.sqrt(2 * d * t)


def grain(c, x, y, r, ink, seed=1, n=7, points=(), fill=0.78, width=1.1):
    """A small crystal: a polygon in a circle with the radius r. points are places on the circle that must be corners."""
    rnd = random.Random(seed)
    turns = [math.atan2(q - y, p - x) % (2 * math.pi) for p, q in points]
    for k in range(n):
        t = (2 * math.pi * (k + 0.28 * rnd.uniform(-1, 1)) / n + seed) % (2 * math.pi)
        if all(abs((t - u + math.pi) % (2 * math.pi) - math.pi) > 0.30 for u in turns):
            turns.append(t)
    c.polygon([(x + r * math.cos(t), y + r * math.sin(t)) for t in sorted(turns)], fill=tint(ink, fill), color=ink, width=width)


def block(c, x0, y0, x1, y1, ink, fill=0.80, width=0.0):
    """A piece of a solid without its outer border, or with one when width is given."""
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint(ink, fill), color=ink if width else tint(ink, fill), width=width or 0.4)


def smooth(points, n=16):
    """A curve through the points that is flat at each of them."""
    out = []
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        for k in range(n):
            s = k / n
            out.append((x0 + (x1 - x0) * s, y0 + (y1 - y0) * (1 - math.cos(math.pi * s)) / 2))
    return [*out, points[-1]]


def octahedron(c, x, y, r, ink, fill=0.7):
    """A clear crystal with eight faces, seen from the side."""
    top, low, left, right, mid = (x, y + r), (x, y - r), (x - 0.8 * r, y + 0.08 * r), (x + 0.8 * r, y + 0.08 * r), (x + 0.22 * r, y - 0.2 * r)
    for face, k in (((top, left, mid), 0.0), ((top, mid, right), -0.14), ((low, left, mid), -0.08), ((low, mid, right), -0.24)):
        c.polygon(list(face), fill=tint(ink, fill + k), color=ink, width=1.1)


__all__ = ["ALO", "AMBER", "BLUE", "CELL", "D", "DAY", "EDGE", "FULL", "GREY", "HOUR", "INK2", "IONS", "MGO", "NEG", "OTHER", "OTHERNEG", "POS", "RIGHT", "ROSE", "SOFT", "SPI", "TEAL", "WRONG", "YEAR",
           "arrow", "block", "clock", "cross", "curve", "empty", "figure", "grain", "hook", "ion", "layer", "lines", "math", "note", "octahedron", "page", "plot", "random", "salt_cube", "smooth", "table", "tens", "thick", "tint", "words"]
