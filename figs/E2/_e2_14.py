"""Shared by the figures of E2, Chapter 14: the numbers of the law for arsenic, the two invented measures, the well of Linden, and an axis
of powers of ten.

Money is violet, a measured value is a filled dot, a computed value a line, and an invented value an open ring. The numbers that more than
one figure draws stand here once.
"""

import itertools
import math

import numpy as np
from _e2_02 import (
    AIR,
    BACK,
    BLUE,
    COMPUTED,
    FILL,
    FINE,
    FULL,
    GREY,
    INK,
    LIFE,
    SKY,
    SOIL,
    STUFF,
    WATER,
    WET,
    Ladder,
    Plot,
    bubble,
    card,
    dots,
    drop,
    figure,
    formula,
    ground,
    house,
    lines,
    number,
    page,
    person,
    room,
    rows,
    sign,
    spread,
    sun,
    ten,
    tint,
    words,
)

MONEY = "#6D28D9"
# 66 FR 6976, 22 January 2001: limit in ug/L, cost in million dollars of 1999 a year at 3 percent, deaths avoided a year (low, high)
RULE = ((20, 66.8, 10.2, 11.3), (10, 180.4, 21.3, 29.8), (5, 414.8, 29.1, 53.7), (3, 697.8, 32.6, 74.1))
_steps = [(b[1] - a[1], b[2] - a[2], b[3] - a[3]) for a, b in itertools.pairwise(RULE)]
assert [round(s[0]) for s in _steps] == [114, 234, 283]
assert [(round(s[0] / s[2]), round(s[0] / s[1])) for s in _steps] == [(6, 10), (10, 30), (14, 81)]


def lives_a(x):
    """Lives that measure A saves with x million, sec:jdg-move and exr:jdg-best-share."""
    return 40 * (1 - np.exp(-np.asarray(x, float) / 3))


def lives_b(y):
    return 25 * (1 - np.exp(-np.asarray(y, float) / 6))


BEST = 2 * math.log(3.2) + 10 / 3
assert round(BEST, 2) == 5.66 and round(float(lives_a(BEST) + lives_b(10 - BEST)), 1) == 46.8
assert round(float(lives_a(10)), 1) == 38.6 and round(float(lives_b(10)), 1) == 20.3

__all__ = [
    "AIR", "BACK", "BEST", "BLUE", "COMPUTED", "FILL", "FINE", "FULL", "GREY", "INK", "LIFE", "MONEY", "RULE", "SKY", "SOIL", "STUFF",
    "WATER", "WET", "Ladder", "Plot", "arrow", "bubble", "card", "dots", "drop", "figure", "formula", "glass", "ground", "house", "lines",
    "lives_a", "lives_b", "math", "np", "number", "page", "person", "powers", "room", "rows", "sign", "spread", "sun", "ten", "tint", "views",
    "well", "words",
]


def arrow(c, p, q, color=INK, width=1.4, **kw):
    c.arrow(p, q, color=color, width=width, **kw)


def views(c, high=5.5):
    """Three cards of equal width with their names. Gives the middle of each."""
    out = []
    for x0, name in ((0.15, "what you see"), (4.65, "the particles"), (9.15, "the symbols")):
        card(c, x0, 0.3, x0 + 4.15, high)
        words(c, x0 + 2.07, high + 0.45, rf"\textbf{{{name}}}")
        out.append(x0 + 2.07)
    return out


def glass(c, x, y, w, h, level=0.8):
    """A drinking glass that stands on (x, y), full to the share level."""
    k = 0.84
    at = lambda t: w / 2 * (k + (1 - k) * t)
    c.polygon([(x - at(0), y), (x + at(0), y), (x + at(level), y + level * h), (x - at(level), y + level * h)], fill=WET, color=None, layer=FILL)
    c.segment((x - at(level), y + level * h), (x + at(level), y + level * h), color=WATER, width=1.1)
    c.path([(x - at(1), y + h), (x - at(0), y), (x + at(0), y), (x + at(1), y + h)], color=INK, width=1.6)


def powers(p, lo, hi, step=1, plain=False):
    """The upright axis of a Plot whose numbers are logarithms: ticks from 10^lo to 10^hi."""
    x0, _, x1, _ = p.frame
    for k in range(lo, hi + 1, step):
        v = p.at(0, k)[1]
        p.c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
        p.c.segment((x0, v), (x1, v), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        words(p.c, x0 - 0.16, v, (f"{10**k:,}" if k > 3 else str(10**k)) if plain and k >= 0 else ten(k), size=FINE, pos="left")


def well(c, x, y, down, s=1.0, shut=False):
    """A well with a roof on the ground at (x, y), its pipe down to y - down. shut puts a board with a cross on it."""
    c.polygon([(x - 0.09 * s, y), (x + 0.09 * s, y), (x + 0.09 * s, y - down), (x - 0.09 * s, y - down)], fill=WET, color=INK, width=0.8)
    c.polygon([(x - 0.42 * s, y), (x + 0.42 * s, y), (x + 0.42 * s, y + 0.4 * s), (x - 0.42 * s, y + 0.4 * s)], fill="#9CA3AF", color=INK, width=0.9)
    for a in (-0.36, 0.36):
        c.segment((x + a * s, y + 0.4 * s), (x + a * s, y + 1.0 * s), color=INK, width=1.1)
    c.polygon([(x - 0.56 * s, y + 1.0 * s), (x + 0.56 * s, y + 1.0 * s), (x, y + 1.4 * s)], fill="#B45309", color=INK, width=0.9)
    if shut:
        for a in (-1, 1):
            c.segment((x - 0.42 * s, y + (0.7 - 0.28 * a) * s), (x + 0.42 * s, y + (0.7 + 0.28 * a) * s), color=STUFF, width=2.6)
