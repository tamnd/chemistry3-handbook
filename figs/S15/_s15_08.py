"""Shared by the figures of S15, Chapter 8: the promise and what is made as bars, a powder on a filter, a spoon and a glass with powder on
them, and the masses of the chapter.

The promise is always a dashed border. What is made is green and fills it. The part that is missing stays white, with a word beside it.
"""

import math
import random

from _s15 import GREY, STRUT, WATER
from _s15_03 import molar

from chb.figlib import FILL, tint
from chb.figlib import particles as pt

M = {s: molar(dict(pt.atoms_of(s))) for s in ("CaCO3", "CaO", "CO2", "CaCl2", "Na2CO3", "NaCl", "Fe2O3", "Fe", "CO", "H2", "H2O", "C6H12O6", "C2H5OH", "C2H4")}
MADE, OTHER, COCOA, STONE = "#15803D", "#B45309", "#7C4A1E", "#6B7280"

_D = 0.78                                         # the distance of two heavy balls that touch, for balls of radius 0.5
_CO3 = [("C", 0.0, 0.0), *[("O", _D * math.cos(math.radians(a)), _D * math.sin(math.radians(a))) for a in (60, 180, 300)]]
UNITS = {"CaCO3": [("Ca", -_D * 2, 0.0), *_CO3],  # a unit of a solid, drawn alone so that it can be counted
         "Fe2O3": [("O", -2 * _D, -0.2), ("Fe", -_D, 0.2), ("O", 0.0, -0.2), ("Fe", _D, 0.2), ("O", 2 * _D, -0.2)]}


# ------------------------------------------------------------------------------------------------------------------ bars
def rect(c, x0, y0, x1, y1, colour=None, k=0.55, width=0.8, dash="solid", edge="ink"):
    """A bar from corner to corner. Without a colour it is white."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=edge, width=width, dash=dash, fill=tint(colour, k) if colour else "white")


def lying(c, x, y, h, parts, each):
    """Parts in a row from x, with their lower edge at y: a list of (value, colour, words). Colour None is a missing part with a dashed border.
    each is the length of 1. Gives the list of the edges."""
    at = [x]
    for value, colour, words in parts:
        a, b = at[-1], at[-1] + value * each
        rect(c, a, y, b, y + h, colour, dash="solid" if colour else "dashed")
        if words:
            c.text(((a + b) / 2, y + h / 2), STRUT + words)
        at.append(b)
    return at


def standing(c, x, y, w, made, promised, each, words="", rest="", colour=MADE):
    """A bar that stands on y with its middle at x: the promise as a dashed border, and what is made in it."""
    if promised > made:
        rect(c, x - w / 2, y, x + w / 2, y + promised * each, dash="dashed", edge="muted")
    rect(c, x - w / 2, y, x + w / 2, y + made * each, colour)
    if words:
        c.text((x, y + max(made, promised) * each + 0.24), STRUT + words)
    if rest:
        c.text((x, y + (made + promised) / 2 * each), STRUT + rest, color="mutedtext")


# ------------------------------------------------------------------------------------------------------------------ things
def heap(c, x, y, w, h, colour=GREY, k=0.86, wet=False, seed=1, dots=16):
    """A heap of powder with the middle of its foot at (x, y). wet puts drops of water on it."""
    pts = [(x - w / 2 + w * i / 20, y + h * math.sin(math.pi * i / 20) ** 0.8 * (1 + 0.05 * math.sin(7.0 * i))) for i in range(21)]
    c.path(pts, closed=True, width=0.9, fill=tint(WATER if wet else colour, 0.72 if wet else k))
    rnd = random.Random(seed)
    for _ in range(dots):
        t = rnd.uniform(0.12, 0.88)
        v = rnd.uniform(0.1, 0.8) * h * math.sin(math.pi * t) ** 0.8
        c.circle((x - w / 2 + w * t, y + v), 0.028, n=8, color=None, fill=tint(colour, 0.1))
    if wet:
        for t, v in ((0.2, 0.55), (0.42, 1.02), (0.66, 0.95), (0.84, 0.5)):
            drop(c, x - w / 2 + w * t, y + v * h, 0.1)


def drop(c, x, y, r=0.12, colour=WATER):
    """A drop of water with its round part at (x, y)."""
    c.path([(x, y + 2.1 * r), *[(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(20, -201, -8)]], closed=True, width=0.6, color=colour, fill=tint(colour, 0.5))


def dust(c, x0, y0, x1, y1, n, colour=GREY, seed=1, r=0.035):
    """Fine grains spread over a part of the page."""
    rnd = random.Random(seed)
    for _ in range(n):
        c.circle((rnd.uniform(x0, x1), rnd.uniform(y0, y1)), r * rnd.uniform(0.7, 1.3), n=10, color=None, fill=tint(colour, 0.05))


def glass(c, x, y, w=1.7, h=1.9, level=0.0, colour=WATER, k=0.8):
    """A glass with straight walls, the middle of its foot at (x, y). level is the height of the liquid as a part of h."""
    if level:
        c.path([(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + level * h), (x - w / 2, y + level * h)], closed=True, color=None, fill=tint(colour, k), layer=FILL)
        c.segment((x - w / 2, y + level * h), (x + w / 2, y + level * h), color=colour, width=0.8)
    c.path([(x - w / 2, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h)], width=1.2)


def funnel(c, x, y, w=2.0, powder=0.0, liquid=0.0, colour=GREY, milk=False):
    """A funnel with a filter paper in it. The tip of the paper is at (x, y). powder and liquid are heights as a part of the paper."""
    h = 0.72 * w
    side = lambda v: v * 0.5 * w * 0.86            # half of the width of the paper at the part v of its height
    if liquid:
        c.path([(x, y), (x + side(liquid), y + liquid * h), (x - side(liquid), y + liquid * h)], closed=True, color=None, fill=tint(GREY if milk else WATER, 0.8), layer=FILL)
        c.segment((x - side(liquid), y + liquid * h), (x + side(liquid), y + liquid * h), color=WATER, width=0.7)
    if powder:
        c.path([(x, y), (x + side(powder), y + powder * h), (x, y + 1.12 * powder * h), (x - side(powder), y + powder * h)], closed=True, width=0.7, fill=tint(colour, 0.78))
    c.path([(x - side(1), y + h), (x, y), (x + side(1), y + h)], width=0.9, dash="dashed")
    c.path([(x - 0.5 * w, y + h), (x - 0.09, y - 0.1), (x - 0.09, y - 0.5)], width=1.2)
    c.path([(x + 0.5 * w, y + h), (x + 0.09, y - 0.1), (x + 0.09, y - 0.38)], width=1.2)
    return y + h


def lump(c, x, y, r=0.75, inside=STONE, skin="white"):
    """A stone that is cut open: its inside is still the start."""
    ring = lambda q: [(x + q * (1 + 0.1 * math.sin(3 * a + 1) + 0.05 * math.sin(5 * a)) * math.cos(a), y + 0.8 * q * (1 + 0.08 * math.sin(4 * a)) * math.sin(a)) for a in [math.radians(d) for d in range(0, 360, 12)]]
    c.path(ring(r), closed=True, width=1.0, fill=skin)
    c.path(ring(0.55 * r), closed=True, width=0.7, fill=tint(inside, 0.55))


def cloud(c, x, y, w, h, words=(), colour=GREY, k=0.88):
    """A cloud of gas with its middle at (x, y)."""
    pts = []
    for d in range(0, 360, 6):
        a = math.radians(d)
        q = 1 + 0.07 * abs(math.sin(4 * a))
        pts.append((x + w / 2 * q * math.cos(a), y + h / 2 * q * math.sin(a)))
    c.path(pts, closed=True, width=0.9, color=colour, fill=tint(colour, k))
    for i, t in enumerate(words):
        c.text((x, y + 0.42 * ((len(words) - 1) / 2 - i)), STRUT + t)


def hand(c, x, y, colour=COCOA, dirty=True):
    """A hand that hangs down, seen from its back, with the middle of its knuckles at (x, y). dirty puts chocolate on the tips."""
    skin = tint("#D97706", 0.82)
    for k, v in enumerate((0.95, 1.1, 1.05, 0.85)):
        u = x - 0.66 + 0.44 * k
        c.rounded_rect(u - 0.19, y - v, u + 0.19, y + 0.2, 0.18, width=0.8, fill=skin)
        if dirty:
            c.rounded_rect(u - 0.19, y - v, u + 0.19, y - v + 0.36, 0.17, width=0.6, fill=tint(colour, 0.25))
    c.rounded_rect(x - 0.88, y, x + 0.88, y + 0.95, 0.25, width=0.8, fill=skin)
    c.rounded_rect(x + 0.72, y - 0.35, x + 1.1, y + 0.6, 0.18, width=0.8, fill=skin)


def smears(c, x, y, w, h, colour=COCOA):
    """What still sticks to the wall of an open cup of `_s15.open_cup` with the same place and size."""
    fill = tint(colour, 0.3)
    for side, low, high, thick in ((-1, 0.42, 0.92, 0.2), (-1, 0.2, 0.5, 0.14), (1, 0.5, 0.85, 0.22), (1, 0.16, 0.6, 0.13)):
        wall = lambda v: x + side * w * (0.42 + 0.08 * v)
        c.path([(wall(low), y + low * h), (wall(low) - side * 0.8 * thick, y + (low + 0.04) * h), (wall(low) - side * thick, y + (low + 0.14) * h), (wall(high) - side * 0.5 * thick, y + (high - 0.08) * h), (wall(high), y + high * h)],
               closed=True, width=0.4, color=colour, fill=fill)


def paper(c, x, y, w, h, lines=(), head="", size=""):
    """A sheet of paper with its middle at (x, y). A line that begins with $ is math."""
    c.path([(x - w / 2, y - h / 2), (x + w / 2, y - h / 2), (x + w / 2, y + h / 2 - 0.35), (x + w / 2 - 0.35, y + h / 2), (x - w / 2, y + h / 2)], closed=True, width=0.9, fill="white")
    c.path([(x + w / 2 - 0.35, y + h / 2), (x + w / 2 - 0.35, y + h / 2 - 0.35), (x + w / 2, y + h / 2 - 0.35)], width=0.7)
    if head:
        c.text((x - w / 2 + 0.32, y + h / 2 - 0.36), head, size="large")
    for i, t in enumerate(lines):
        v = y + 0.5 * ((len(lines) - 1) / 2 - i) - (0.12 if head else 0)
        if t.startswith("$"):
            c.label((x, v), t.strip("$"), pos="center", size=size)
        else:
            c.text((x, v), STRUT + t, size=size)


def steps(q, n):
    """What is left after 0, 1, ..., n equal steps that keep q percent each, in percent."""
    return [100 * (q / 100) ** k for k in range(n + 1)]


def short(v):
    """100, 72.9 or 59.0: whole numbers from the first two steps stay whole."""
    return f"{v:.0f}" if abs(v - round(v)) < 1e-9 else f"{v:.1f}"


__all__ = ["COCOA", "M", "MADE", "OTHER", "STONE", "UNITS", "cloud", "drop", "dust", "funnel", "glass", "hand", "heap", "lump", "lying", "paper", "rect", "short", "smears", "standing", "steps"]
