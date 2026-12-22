"""Shared by the figures of F2, Chapter 7, from Section 7.3 on: conical flasks, crystals of a product and spots of dirt.

The sizes are centimetres of the real thing. A conical flask of 100 mL is 6.4 cm wide and 10.5 cm high.
"""

import math
import random

from _f2_07 import DEEP, STEEL, WATER, tint  # noqa: F401

PRODUCT = "#B3472F"
DIRT = "#4A3A20"
ICE = "#DDEBF3"


def inner(w, h, neck, z):
    """Half of the width of a conical flask at the height z."""
    low, high = 0.55, 0.74 * h
    if z <= low:
        return w / 2 - 0.35 * (1 - z / low) ** 2
    if z >= high:
        return neck
    return w / 2 + (neck - w / 2) * (z - low) / (high - low)


def conical(c, at, w=6.4, h=10.5, neck=1.15, level=0.0, fill=DEEP, tilt=False):
    """A conical flask with its middle of the ground at `at`. The liquid is drawn first, then the glass."""
    x, y = at
    if level:
        zs = [level * k / 24 for k in range(25)]
        c.path([(x - inner(w, h, neck, z), y + z) for z in zs] + [(x + inner(w, h, neck, z), y + z) for z in reversed(zs)], closed=True, color=None, fill=fill)
        r = inner(w, h, neck, level)
        c.segment((x - r, y + level), (x + r, y + level), color=WATER, width=0.8)
    zs = [0, 0.1, 0.25, 0.4, 0.55, 0.74 * h, h]
    side = [(inner(w, h, neck, z), z) for z in zs] + [(neck + 0.22, h + 0.12)]
    c.path([(x - r, y + z) for r, z in reversed(side)] + [(x + r, y + z) for r, z in side], width=1.1)
    return y + h


def lid(c, at, w=3.4):
    """A watch glass on the mouth of a flask."""
    x, y = at
    c.path([(x - w / 2, y + 0.45), (x - 0.8, y + 0.18), (x + 0.8, y + 0.18), (x + w / 2, y + 0.45)], width=1.6, color=STEEL, smooth=True)


def plate_crystal(c, p, size, turn, colour=PRODUCT, fill=0.6):
    """One flat crystal, seen from the side: a rectangle that is three times as long as high."""
    a = math.radians(turn)
    pts = [(-1, -0.3), (0.86, -0.3), (1, 0.0), (0.86, 0.3), (-1, 0.3)]
    c.path([(p[0] + size * (u * math.cos(a) - v * math.sin(a)), p[1] + size * (u * math.sin(a) + v * math.cos(a))) for u, v in pts], closed=True, fill=tint(colour, fill), color=colour, width=0.6)


def crystals(c, inside, box, n, size, seed=3, flat=40, colour=PRODUCT, gap=1.25):
    """Crystals at random in a region, which may touch."""
    rnd, put = random.Random(seed), []
    for _ in range(40000):
        if len(put) == n:
            break
        p, s = (rnd.uniform(box[0], box[1]), rnd.uniform(box[2], box[3])), size * rnd.uniform(0.75, 1.2)
        if inside(*p) and all(math.dist(p, q) > gap * size for q in put):
            put.append(p)
            plate_crystal(c, p, s, rnd.uniform(-flat, flat), colour)
    return put


def spot(c, p, r=0.13):
    """A molecule of dirt."""
    c.circle(p, r, fill=DIRT, color=None)


def steam(c, at, w=1.4, h=2.0, n=3):
    """Wavy lines over something hot."""
    x, y = at
    for k in range(n):
        u = x + w * (k / (n - 1) - 0.5) if n > 1 else x
        c.path([(u + 0.18 * math.sin(2 * math.pi * t / 8), y + h * t / 12) for t in range(13)], color="muted", width=0.8, smooth=True)
