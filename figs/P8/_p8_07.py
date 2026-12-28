"""The numbers and the holes of P8, Chapter 7: nitrogen at 77 K in round holes, and mercury before a door. Lengths are in nm, volumes in mL/g, uptakes in mmol/g."""

import math

import numpy as np
from _p8_seats import FILL, GREY, INK, SOLID, WATER, tint

LK, LK_WATER, LAYER, LIQUID, DOOR = 0.953, 1.05, 0.354, 0.0346, 1.483
STONE, METAL = SOLID, "#8A94A3"


def coat(x):
    """Thickness of the layer on an open wall."""
    return LAYER * (5 / -np.log(x)) ** (1 / 3)


def width(x, face=1):
    """Width of the hole at rest. face=1 is the inside of a ball, face=2 the inside of a tube."""
    return 2 * (LK / face / -np.log(x) + coat(x))


def pressure(d, face=1):
    """The relative pressure at which a hole of the width d is at rest."""
    a, b = 1e-4, 1 - 1e-7
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if width(m, face) < d else (a, m)
    return a


def hole(x, d, v, full):
    """Uptake of round holes of the width d with the volume v. `full` says at which x they are full."""
    t = np.minimum(coat(x), d / 2)
    return np.where(x >= full, v, v * (1 - (1 - 2 * t / d) ** 2)) / LIQUID


assert abs(width(0.5) - 4.12) < 0.02 and abs(pressure(10) - 0.789) < 0.002 and abs(pressure(10, 2) - 0.882) < 0.002


def ring(x, y, r, a, b, n=40):
    return [(x + r * math.cos(t), y + r * math.sin(t)) for t in np.linspace(a, b, n)]


def tube(c, x0, x1, y, half, coat=0.0, fill=None, wall=0.45, faces=(False, False), bulge=0.0, liquid=WATER, k=0.6):
    """A straight hole from x0 to x1 in a block of stone, cut along its length. coat is the thickness of the layer on both walls.

    fill=(a, b) is the piece that is full. faces says whether its left and right end are hollow faces that reach from coat to coat.
    """
    for s in (1, -1):
        c.polygon([(x0, y + s * half), (x1, y + s * half), (x1, y + s * (half + wall)), (x0, y + s * (half + wall))], fill=STONE, color=None, layer=FILL)
        if coat:
            c.polygon([(x0, y + s * half), (x1, y + s * half), (x1, y + s * (half - coat)), (x0, y + s * (half - coat))], fill=tint(liquid, k), color=None, layer=FILL)
        c.segment((x0, y + s * half), (x1, y + s * half), color=INK, width=1.1)
    r = half - coat
    if fill:
        a, b = fill
        left = ring(a - r, y, r, -math.pi / 2, math.pi / 2) if faces[0] else [(a, y - r), (a, y + r)]
        right = ring(b + r, y, r, math.pi / 2, 3 * math.pi / 2) if faces[1] else [(b, y + r), (b, y - r)]
        if faces[0]:
            left = [(a - r, y - r), *left, (a - r, y + r)]
        if faces[1]:
            right = [(b + r, y + r), *right, (b + r, y - r)]
        c.polygon([*left, *right], fill=tint(liquid, k), color=None, layer=FILL)
        for on, side in zip(faces, (left, right), strict=True):
            if on:
                c.path(side, color=liquid, width=1.8)
        if coat:
            for s in (1, -1):
                if faces[0]:
                    c.segment((x0, y + s * r), (a - r, y + s * r), color=liquid, width=1.3)
                if faces[1]:
                    c.segment((b + r, y + s * r), (x1, y + s * r), color=liquid, width=1.3)
    elif coat:
        for s in (1, -1):
            c.segment((x0, y + s * r), (x1, y + s * r), color=liquid, width=1.3)


def block(c, x0, y0, x1, y1, fill=STONE, edge=INK, width=1.1):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=fill, color=edge, width=width, layer=FILL)


def spot(c, x, y, r, fill="white", edge=INK, width=1.0):
    c.circle((x, y), r, color=edge, fill=fill, width=width)


__all__ = ["DOOR", "GREY", "LAYER", "LIQUID", "LK", "LK_WATER", "METAL", "STONE", "block", "coat", "hole", "pressure", "ring", "spot", "tube", "width"]
