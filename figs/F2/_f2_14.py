"""Shared by the figures of F2, Chapter 14: rooms from above, people from above and on the floor, flames and smoke.

A room from above is drawn in metres. The colours say one thing in the whole chapter: WAY is the way of a person, HOT is fire, GOOD is what
helps, BAD is what harms, SPILL is a liquid on the floor.
"""

import math

from _f2_01 import CLOTH, HAIR, SKIN, STEEL, WATER, WAY, WOOD, bubble, person, table, words

from chb.figlib import tint

HOT = "#C8481B"
FLAME = "#E88A1F"
GOOD = "#0F6868"
BAD = "#B3471B"
SPILL = "#C08A1E"
SMOKE = "#7C8087"


def above(c, x, y, cloth=CLOTH[0], r=0.17, turn=0.0):
    """A person from above: shoulders and head. turn is the direction of the shoulders in degrees."""
    a = math.radians(turn)
    pts = []
    for i in range(36):
        t = i * math.pi / 18
        u, v = 1.75 * r * math.cos(t), 0.85 * r * math.sin(t)
        pts.append((x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)))
    c.path(pts, closed=True, fill=tint(cloth, 0.2), color=cloth, width=0.7)
    c.circle((x, y), 0.72 * r, fill=HAIR, color=None)


def flame(c, x, y, h=1.0, w=None):
    """A flame with its foot at (x, y)."""
    w = w or 0.62 * h
    for k, colour in ((1.0, HOT), (0.62, FLAME), (0.3, "#F6D55C")):
        a, b = w * k / 2, h * k
        c.path([(x, y), (x + 0.8 * a, y + 0.08 * b), (x + a, y + 0.32 * b), (x + 0.55 * a, y + 0.6 * b), (x + 0.12 * a, y + b), (x - 0.12 * a, y + 0.66 * b), (x - 0.5 * a, y + 0.72 * b),
                (x - a, y + 0.34 * b), (x - 0.8 * a, y + 0.08 * b)], closed=True, smooth=True, fill=colour, color=None)


def smoke(c, x0, x1, y0, y1):
    """A layer of smoke under a ceiling at y1, with a wavy lower side."""
    n = 60
    low = [(x0 + (x1 - x0) * i / n, y0 + 0.1 * math.sin(2 * math.pi * 4 * i / n) + 0.05 * math.sin(2 * math.pi * 9 * i / n)) for i in range(n + 1)]
    c.path([(x0, y1), *low, (x1, y1)], closed=True, fill=tint(SMOKE, 0.45), color=None)


def blob(c, x, y, a, b, colour=SPILL, k=0.55, seed=1.0, width=0.8):
    """A puddle from above."""
    pts = []
    for i in range(72):
        t = i * math.pi / 36
        r = 1 + 0.035 * math.sin(3 * t + seed) + 0.03 * math.sin(5 * t + 2 * seed)
        pts.append((x + a * r * math.cos(t), y + b * r * math.sin(t)))
    c.path(pts, closed=True, fill=tint(colour, k), color=colour, width=width)


def shards(c, x, y, s=1.0):
    """Pieces of glass on a floor."""
    for u, v, a in ((-0.55, 0.02, 0.3), (-0.2, 0.0, 0.42), (0.18, 0.02, 0.36), (0.52, 0.0, 0.28), (0.0, 0.16, 0.22)):
        c.polygon([(x + s * u, y + s * v), (x + s * (u + a * 0.75), y + s * (v + 0.04)), (x + s * (u + 0.35 * a), y + s * (v + a))], fill=tint(WATER, 0.75), color=STEEL, width=0.8)


def door_side(c, x, y, h=2.3, w=1.1, open_=False):
    """A door from the front."""
    c.polygon([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)], fill=tint(GOOD, 0.75 if not open_ else 0.92), color=GOOD, width=1.2)
    c.circle((x + 0.32 * w, y + 0.47 * h), 0.06, fill=GOOD, color=None)


def lying(c, x, y, h, cloth=CLOTH[0], face=True):
    """A person who lies on the floor, the head on the left, h long, with the hands over the face."""
    c.path([(x + 0.42 * h, y + 0.075 * h), (x + 0.92 * h, y + 0.06 * h)], color=tint("ink", 0.45), width=11 * h / 3)
    c.path([(x + 0.95 * h, y + 0.03 * h), (x + 0.95 * h, y + 0.13 * h)], color="ink", width=1.4 * h)
    c.path([(x + 0.2 * h, y + 0.005 * h), (x + 0.24 * h, y + 0.16 * h), (x + 0.52 * h, y + 0.15 * h), (x + 0.54 * h, y + 0.0 * h)], closed=True, fill=cloth, color=cloth, width=0.8)
    c.circle((x + 0.105 * h, y + 0.105 * h), 0.1 * h, fill=tint(SKIN, 0.35), color=SKIN, width=0.7)
    c.path([(x + 0.105 * h + 0.103 * h * math.cos(math.radians(t)), y + 0.105 * h + 0.103 * h * math.sin(math.radians(t))) for t in range(95, 270, 7)] + [(x + 0.06 * h, y + 0.1 * h)],
           closed=True, fill=HAIR, color=HAIR, width=0.5)
    if face:
        c.path([(x + 0.26 * h, y + 0.13 * h), (x + 0.21 * h, y + 0.2 * h), (x + 0.13 * h, y + 0.16 * h)], color=tint(cloth, 0.2), width=6.5 * h / 3)
        c.circle((x + 0.125 * h, y + 0.145 * h), 0.036 * h, fill=tint(SKIN, 0.2), color=SKIN, width=0.5)


__all__ = ["BAD", "CLOTH", "FLAME", "GOOD", "HAIR", "HOT", "SKIN", "SMOKE", "SPILL", "STEEL", "WATER", "WAY", "WOOD", "above", "blob", "bubble", "door_side", "flame", "lying", "person", "shards",
           "smoke", "table", "tint", "words"]
