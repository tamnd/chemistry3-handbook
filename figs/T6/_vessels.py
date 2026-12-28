"""The three ideal vessels of T6, cut open and not to scale: a batch, a stirred tank and a tube. Every chapter of T6 takes them from here.

    t = tank(c, 3, 2, w=2.4, h=2.2)           # the middle of the bottom at (3, 2); gives the places of the inlet, the outlet and the liquid
    u = tube(c, 7, 3, length=5, h=0.8)        # the left end of the axis at (7, 3)
    b = batch(c, 12, 2)

No vessel has a size, a wall that one could build, a pressure or a name. The colour of the liquid is a share of the colour of A: `left` is the
share of A that is still there, from 1 (as in the feed) to 0.
"""

import math

from _t6 import A, BACK, FILL, GREY, MAIN, MARK, STEEL, TANK, TUBE, rect, tint

PIPE = 0.16                                              # half the width of a pipe, cm


def shade(left):
    """The colour of a liquid with this share of A."""
    return tint(A, 0.93 - 0.55 * left)


def stirrer(c, x, y0, y1, r=0.5, colour="ink"):
    """A shaft with two blades, and the sign of its turning."""
    c.segment((x, y1), (x, y0), color=colour, width=1.6)
    for s in (-1, 1):
        c.polygon([(x, y0 + 0.05), (x + s * r, y0 + 0.16), (x + s * r, y0 - 0.12), (x, y0 - 0.05)], fill=tint(GREY, 0.35), color=colour, width=0.8)
    c.path([(x - 0.3, y1 - 0.12), (x - 0.12, y1 - 0.2), (x + 0.12, y1 - 0.2), (x + 0.3, y1 - 0.12)], color=colour, width=0.9, arrow="->")


def _pot(c, x, y, w, h, level, left, colour):
    top = y + level * h
    c.path([(x - w / 2, top), (x - w / 2, y + 0.18), (x - w / 2 + 0.18, y), (x + w / 2 - 0.18, y), (x + w / 2, y + 0.18), (x + w / 2, top)], closed=True, color=None, width=0, fill=shade(left), layer=BACK)
    c.path([(x - w / 2, y + h), (x - w / 2, y + 0.18), (x - w / 2 + 0.18, y), (x + w / 2 - 0.18, y), (x + w / 2, y + 0.18), (x + w / 2, y + h)], color=colour, width=2.2)
    c.segment((x - w / 2, top), (x + w / 2, top), color=colour, width=0.8, dash="solid")
    return top


def batch(c, x, y, w=1.9, h=2.0, level=0.72, left=0.5, stir=True, colour=GREY):
    """A pot with a stirrer and no pipes."""
    top = _pot(c, x, y, w, h, level, left, colour)
    if stir:
        stirrer(c, x, y + 0.45, y + h + 0.45, r=0.28 * w)
    return {"top": top, "box": (x - w / 2, y, x + w / 2, top)}


def tank(c, x, y, w=2.4, h=2.2, level=0.72, left=1 / 3, stir=True, colour=TANK, reach=0.9, arrows=True, feed=1.0):
    """A stirred tank with a pipe in from the left top and a pipe out at the right, at the level of the liquid."""
    top = _pot(c, x, y, w, h, level, left, colour)
    p = PIPE
    xl, xr, yi, yo = x - w / 2, x + w / 2, y + h + 0.35, top - 0.35
    # the pipe in: over the rim and down
    c.path([(xl - reach, yi + p), (xl + 0.55 + p, yi + p), (xl + 0.55 + p, top + 0.12), (xl + 0.55 - p, top + 0.12), (xl + 0.55 - p, yi - p), (xl - reach, yi - p)], closed=True, color=None, width=0, fill=shade(feed), layer=FILL)
    c.path([(xl - reach, yi + p), (xl + 0.55 + p, yi + p), (xl + 0.55 + p, top + 0.12)], color=colour, width=1.4)
    c.path([(xl - reach, yi - p), (xl + 0.55 - p, yi - p), (xl + 0.55 - p, top + 0.12)], color=colour, width=1.4)
    # the pipe out
    rect(c, xr - 0.03, yo - p, xr + reach, yo + p, colour=None, width=0, fill=shade(left), layer=FILL)
    c.segment((xr, yo + p), (xr + reach, yo + p), color=colour, width=1.4)
    c.segment((xr, yo - p), (xr + reach, yo - p), color=colour, width=1.4)
    if stir:
        stirrer(c, x + 0.12, y + 0.45, y + h + 0.75, r=0.26 * w)
    if arrows:
        c.arrow((xl - reach + 0.1, yi), (xl - 0.1, yi), color="ink", width=1.3)
        c.arrow((xr + 0.12, yo), (xr + reach + 0.35, yo), color="ink", width=1.3)
    return {"in": (xl - reach, yi), "out": (xr + reach + 0.35, yo), "top": top, "box": (xl, y, xr, top)}


def tube(c, x, y, length=5.0, h=0.8, left=lambda s: 2.718281828 ** (-2 * s), colour=TUBE, parts=24, arrows=True, reach=0.6, lines=0):
    """A tube from (x, y) to the right. left(s) is the share of A at the part s of the way, and lines cuts it into slices."""
    for k in range(parts):
        rect(c, x + length * k / parts, y - h / 2, x + length * (k + 1) / parts + (0.01 if k + 1 < parts else 0), y + h / 2, colour=None, width=0, fill=shade(left((k + 0.5) / parts)), layer=BACK)
    c.segment((x, y + h / 2), (x + length, y + h / 2), color=colour, width=2.2)
    c.segment((x, y - h / 2), (x + length, y - h / 2), color=colour, width=2.2)
    for k in range(1, lines):
        c.segment((x + length * k / lines, y - h / 2), (x + length * k / lines, y + h / 2), color=colour, width=0.6, layer=MAIN)
    if arrows:
        c.arrow((x - reach - 0.1, y), (x - 0.06, y), color="ink", width=1.3)
        c.arrow((x + length + 0.06, y), (x + length + reach + 0.1, y), color="ink", width=1.3)
    return {"in": (x - reach - 0.1, y), "out": (x + length + reach + 0.1, y), "box": (x, y - h / 2, x + length, y + h / 2)}


def coil(c, x, y, w=2.4, turns=4, gap=0.42, colour=TUBE, left=lambda s: 2.718281828 ** (-2 * s), thick=6.0):
    """A long tube laid in bends, from the left top to the right bottom. Gives both ends."""
    pts = []
    for k in range(turns):
        yy, d = y - k * gap, 1 if k % 2 == 0 else -1
        xa, xb = (x, x + w) if d == 1 else (x + w, x)
        pts += [(xa + (xb - xa) * i / 10, yy) for i in range(11)]
        if k + 1 < turns:
            pts += [(xb + d * gap / 2 * math.sin(math.pi * i / 8), yy - gap / 2 + gap / 2 * math.cos(math.pi * i / 8)) for i in range(1, 8)]
    c.path(pts, color=colour, width=thick + 2.6, layer=FILL)
    n = len(pts) - 1
    for i in range(n):                                   # a disc at each joint closes the seam of two straight pieces
        if i:
            c.circle(pts[i], thick * 0.0352 / 2, color=None, width=0, fill=shade(left((i + 0.5) / n)), layer=MAIN)
        c.path([pts[i], pts[i + 1]], color=shade(left((i + 0.5) / n)), width=thick, layer=MAIN)
    return pts[0], pts[-1]
