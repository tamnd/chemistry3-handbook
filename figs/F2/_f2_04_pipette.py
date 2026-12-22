"""Shared by the figures of F2, Section 4.4: a pipette with one mark, a bulb to fill it, and a glass that it stands in. In centimetres."""

import math

from _f2_04 import STEEL, WATER

from chb.figlib import tint


def outline(r=0.35, bulb=0.85, low=8.0, body=6.0, high=11.0, tip=0.09):
    """(radius, height) from the tip up: the lower tube, the wide body and the upper tube."""
    return [(tip, 0), (r, 1.6), (r, low), (bulb, low + 1), (bulb, low + body - 1), (r, low + body), (r, low + body + high)]


def cut(shape, y0, y1):
    """The part of an outline between two heights."""
    def at(z):
        for (r0, z0), (r1, z1) in zip(shape, shape[1:], strict=False):
            if z0 <= z <= z1:
                return r0 + (r1 - r0) * (z - z0) / (z1 - z0)
        return shape[-1][0]
    return [(at(y0), y0), *[p for p in shape if y0 < p[1] < y1], (at(y1), y1)]


def pipette(c, tip, level=None, low=0.0, mark=16.5, shape=None, lean=0.0, colour=WATER, width=0.9, film=False):
    """A pipette with its tip at `tip`, water from the height low to level, and a ring at `mark`. lean in degrees."""
    shape = shape or outline()
    a = math.radians(lean)

    def put(x, z):
        return (tip[0] + x * math.cos(a) + z * math.sin(a), tip[1] - x * math.sin(a) + z * math.cos(a))

    def ring(part):
        return [put(-r, z) for r, z in part] + [put(r, z) for r, z in reversed(part)]
    c.path(ring(shape), closed=True, fill="white", color=None)
    if level:
        c.path(ring(cut(shape, low, level)), closed=True, fill=tint(colour, 0.6), color=None)
        r = cut(shape, low, level)[-1][0]
        c.segment(put(-r, level), put(r, level), color=colour, width=0.9)
    if film:
        for s in (-1, 1):
            c.path([put(s * (r - 0.07), z) for r, z in cut(shape, 0.6, mark)], color=tint(colour, 0.3), width=1.3)
    for s in (-1, 1):
        c.path([put(s * r, z) for r, z in shape], width=width)
    if mark:
        c.segment(put(-0.62, mark), put(0.62, mark), width=1.3)
    return put(0, shape[-1][1]), put(0, mark or 0)


def bulb(c, at, squeezed=False, size=1.0):
    """A rubber bulb on the top of a pipette, with its neck at `at`."""
    x, y = at
    w, h = (0.95, 4.4) if squeezed else (1.75, 4.2)
    n = 24
    pts = [(x - 0.42 * size, y - 0.7), (x - 0.42 * size, y + 0.3)]
    pts += [(x - size * (0.42 + (w - 0.42) * math.sin(math.pi * i / n) ** 0.8) * (1 if i < n else 0.3), y + size * (0.3 + h * i / n)) for i in range(1, n)]
    right = [(2 * x - u, v) for u, v in reversed(pts)]
    c.path(pts + right, closed=True, fill=tint("#B3471B", 0.55), width=0.9)


def glass(c, x, y, w, h, water=0.0, colour=WATER):
    """A beaker, w wide, with water to the height `water`."""
    if water:
        c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + water), (x - w / 2, y + water)], fill=tint(colour, 0.72), color=None)
        c.segment((x - w / 2, y + water), (x + w / 2, y + water), color=colour, width=0.8)
    c.path([(x - w / 2 - 0.25, y + h), (x - w / 2, y + h - 0.25), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.0)


__all__ = ["STEEL", "WATER", "bulb", "cut", "glass", "outline", "pipette"]
