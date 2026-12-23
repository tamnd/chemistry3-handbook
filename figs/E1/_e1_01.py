"""Shared by the figures of E1 Chapter 1: things at a sink, a hand, a molecule of water, and shapes that grow together."""

import csv
import math
import os

from _e1 import FAT, METAL, SOLID, TAIL, WATER, polar

from chb.figlib import FILL, MAIN, tint
from chb.figlib import elements as el

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
SKIN = "#D9A27E"
CREAM = "#F3E6C4"
SCUM = "#8A857A"
STRUT = r"\strut "


def rows(path):
    """The rows of a data extract. path is written as a whole string in the program, from the root of the repository."""
    with open(os.path.join(ROOT, path)) as f:
        return list(csv.DictReader(f))


def put(o, pts, s=1.0, m=1):
    """Points moved to o, in the scale s, and mirrored left to right with m=-1."""
    return [(o[0] + m * s * x, o[1] + s * y) for x, y in pts]


def rod(p, angle, length, r):
    """A finger or a pipe: a rod with round ends, as a closed line."""
    q = polar(p, angle, length)
    return [polar(q, angle - 90 + 9 * k, r) for k in range(21)] + [polar(p, angle + 90 + 9 * k, r) for k in range(21)]


def union(c, shapes, fill, colour="ink", width=0.8, layer=MAIN):
    """Closed shapes that overlap, drawn as one shape: the outline of all first, then the inside of all."""
    for s in shapes:
        c.path(s, closed=True, color=colour, width=2 * width, fill=colour, layer=layer)
    for s in shapes:
        c.path(s, closed=True, color=None, fill=fill, layer=layer)


def hand(c, o, s=1.0, m=1, turn=0.0, fill=SKIN, spread=1.0):
    """An open hand with the middle of the wrist at o. It points up for turn=0. s is the size: at 1 it is 1.9 high."""
    def t(pts):
        a = math.radians(turn)
        return put(o, [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in pts], s, m)
    parts = [[(-0.3, -0.35), (0.3, -0.35), (0.42, 0.25), (0.4, 0.95), (-0.4, 0.95), (-0.42, 0.3)]]
    for (x, y), a, length, r in (((-0.29, 0.9), 90 + 8 * spread, 0.52, 0.115), ((-0.09, 0.92), 90 + 2 * spread, 0.68, 0.115),
                                 ((0.12, 0.92), 90 - 3 * spread, 0.62, 0.115), ((0.31, 0.88), 90 - 10 * spread, 0.44, 0.1),
                                 ((-0.3, 0.35), 90 + 42 * spread, 0.6, 0.13)):
        parts.append(rod((x, y), a, length, r))
    union(c, [t(p) for p in parts], fill, width=0.7)


def tap(c, o, s=1.0, m=1):
    """A tap whose mouth is at o."""
    pipe = [[(-0.16, 0), (0.16, 0), (0.16, 0.45), (-0.16, 0.45)], rod((0, 0.5), 0, 1.3, 0.17), [(1.15, 0.2), (1.5, 0.2), (1.5, 0.8), (1.15, 0.8)],
            [(0.62, 0.6), (0.82, 0.6), (0.82, 0.92), (0.62, 0.92)], rod((0.42, 0.98), 0, 0.6, 0.09)]
    union(c, [put(o, p, s, m) for p in pipe], "#C9CED6", width=0.7)


def stream(c, x, y0, y1, w=0.12):
    """Water that runs down from the height y0 to y1."""
    c.path([(x - w, y0), (x + w, y0), (x + 0.8 * w, y1), (x - 0.8 * w, y1)], closed=True, color=None, fill=tint(WATER, 0.55))
    c.segment((x - 0.3 * w, y0), (x - 0.25 * w, y1), color="white", width=0.8)


def bead(c, p, r, flat=1.0):
    """A round drop of water with a light spot."""
    pts = [(p[0] + r * math.cos(math.radians(10 * k)), p[1] + flat * r * math.sin(math.radians(10 * k))) for k in range(36)]
    c.path(pts, closed=True, color=WATER, width=0.7, fill=tint(WATER, 0.7))
    c.circle((p[0] - 0.35 * r, p[1] + 0.35 * r * flat), 0.18 * r, color=None, fill="white")


def ellipse(p, a, b, n=72, a0=0, a1=360):
    return [(p[0] + a * math.cos(math.radians(a0 + (a1 - a0) * k / n)), p[1] + b * math.sin(math.radians(a0 + (a1 - a0) * k / n))) for k in range(n + 1)]


def foam(c, x0, x1, y0, y1, r=0.17, seed=0):
    """A hill of bubbles between two heights."""
    k, y = seed, y0 + r
    while y < y1:
        x = x0 + r * (1 + (k % 2) * 0.7)
        while x < x1 - 0.5 * r:
            s = r * (0.75 + 0.35 * ((k * 0.618034) % 1))
            c.circle((x, y), s, color=WATER, width=0.5, fill="white", n=30)
            x += 1.65 * r
            k += 1
        y += 1.25 * r
        k += 1


def h2o(c, p, turn=0.0, r=0.2, bond=0.27, half=52.25):
    """A molecule of water: the red ball is oxygen, the two white ones are hydrogen. turn is the direction between them.
    Gives the places of the two hydrogen atoms."""
    out = [polar(p, turn + s * half, bond) for s in (1, -1)]
    for q in out:
        el.atom(c, q, "H", r=0.62 * r, show="none")
    el.atom(c, p, "O", r=r, show="none")
    return out


def bubble_text(c, p, letter, colour="ink", r=0.26):
    """A letter in a circle, for a place that a question names."""
    c.circle(p, r, color=colour, width=1.0, fill="white")
    c.text(p, letter, pos="center", color=colour)


def jar(c, x, y, w, h, level, fill=tint(WATER, 0.8), lid=True):
    """A closed jar with its lower left corner at (x, y), filled to the height `level`. Gives the height of the water."""
    c.rounded_rect(x, y, x + w, y + level, 0.12, color=None, fill=fill, layer=FILL)
    c.segment((x + 0.04, y + level), (x + w - 0.04, y + level), color=WATER, width=0.9)
    c.rounded_rect(x, y, x + w, y + h, 0.16, color="ink", width=1.0)
    if lid:
        c.rounded_rect(x + 0.08, y + h, x + w - 0.08, y + h + 0.36, 0.06, color="ink", width=0.9, fill="#C9CED6")
    return y + level


__all__ = ["CREAM", "FAT", "FILL", "METAL", "ROOT", "SCUM", "SKIN", "SOLID", "STRUT", "TAIL", "WATER", "bead", "bubble_text", "ellipse", "foam",
           "h2o", "hand", "jar", "polar", "put", "rod", "rows", "stream", "tap", "tint", "union"]
