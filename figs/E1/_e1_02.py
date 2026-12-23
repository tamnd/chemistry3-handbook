"""Shared by the figures of E1 Chapter 2: a hair with its scales, its surface in water, and a lock that hangs.

The scales lie as on a roof: the plate that is nearer to the root lies on the next one, and its free edge points to the
end of the hair. In each drawing the root is on the left or at the top, and the scales are far too large.
"""

import math

from _e1 import polar
from _e1_01 import SKIN, STRUT, ellipse, rod, rows, tint, union

from chb.figlib import FILL

HAIR, INSIDE = "#92602F", "#EAD3B5"                     # the edge of a hair and its inside
SULFUR = "#A16207"


def roof(x0, x1, y, step, lift, flip=1):
    """The outline of the scales in a side view, from the root at x0 to the end at x1, as a list of points. Each plate
    rises by `lift` to its free edge and drops there on the next one. flip=-1 is the lower side of the hair."""
    pts, x = [(x0, y)], x0
    while x + step <= x1 + 1e-6:
        x += step
        pts += [(x, y + flip * lift), (x + 0.04 * step, y)]
    pts.append((x1, y))
    return pts


def ground(c, x0, x1, y0, y, step=1.0, lift=0.16, plate=0.12, fill=INSIDE):
    """The upper part of a hair in water or in air, cut along its length: the inside from y0 up to the scales at y."""
    top = roof(x0, x1, y, step, lift)
    c.path([(x0, y0), *top, (x1, y0)], closed=True, color=None, fill=fill, layer=FILL)
    c.path(top, color=HAIR, width=1.2)
    x = x0
    while x + step <= x1 + 1e-6:                        # the lower face of each plate, which runs on under the plate before it
        c.segment((x + step, y), (x + 0.12 * step, y - plate), color=HAIR, width=0.5)
        x += step


def fibre(c, x0, x1, y, w, step=0.5, lift=0.05, fill=INSIDE, edge=HAIR, width=0.9):
    """A whole hair from the side, w wide, with the edges of its scales across it."""
    up, down = roof(x0, x1, y + w / 2, step, lift), roof(x0, x1, y - w / 2, step, lift, -1)
    c.path(up + down[::-1], closed=True, color=edge, width=width, fill=fill, layer=FILL)
    x, k = x0 + step, 0
    while x < x1 - 0.2 * step:
        pts = [(x - 0.55 * step * (2 * t - 1) ** 2 + 0.07 * step * math.sin(9 * t + 2.1 * k), y + (w / 2 + lift) * (2 * t - 1)) for t in [j / 16 for j in range(17)]]
        c.path(pts, color=edge, width=0.55 * width)
        x, k = x + step, k + 1


def finger(c, tip, angle, length=2.4, r=0.42):
    """The end of a finger with its nail, whose tip is at `tip`. angle is the direction from the tip to the hand."""
    p = polar(tip, angle, r)
    union(c, [rod(p, angle, length, r)], SKIN, width=0.8)
    q = polar(polar(p, angle + 90, 0.45 * r), angle, 0.12)
    a = math.radians(angle)
    c.path([(q[0] + x * math.cos(a) - y * math.sin(a), q[1] + x * math.sin(a) + y * math.cos(a)) for x, y in ellipse((0.08, 0), 0.34 * r / 0.42, 0.16 * r / 0.42)],
           closed=True, color="#A56B4A", width=0.6, fill="#F4DCCB")


def coil(p, q, turns, a, n=24):
    """A line that runs from p to q in loops of the half width a, as a curl from the side."""
    d = math.dist(p, q)
    ux, uy = (q[0] - p[0]) / d, (q[1] - p[1]) / d
    out = []
    for k in range(turns * n + 1):
        t = 2 * math.pi * k / n
        along = d * k / (turns * n) + 0.45 * a * (1 - math.cos(t))
        across = a * math.sin(t)
        out.append((p[0] + ux * along - uy * across, p[1] + uy * along + ux * across))
    return out


def bridge(c, p, q, colour=SULFUR, r=0.1, width=2.0):
    """A sulfur bridge between two chains: two balls and the bond between them."""
    m = [(p[0] + s * (q[0] - p[0]), p[1] + s * (q[1] - p[1])) for s in (0.36, 0.64)]
    for a, b in ((p, m[0]), (m[1], q)):
        c.segment(a, b, color="ink", width=0.9)
    c.segment(*m, color=colour, width=width)
    for s in m:
        c.circle(s, r, color="ink", width=0.5, fill="#FACC15")


__all__ = ["FILL", "HAIR", "INSIDE", "SKIN", "STRUT", "SULFUR", "bridge", "coil", "ellipse", "fibre", "finger", "ground", "polar", "rod", "roof", "rows", "tint", "union"]
