"""Shared by the figures of E2, Chapter 12: the numbers of the invented yard, a ground of grains, layers cut open, a hill of waste, a plume
from above, and an axis of powers of ten.

The solvent is red as in the whole volume, and water is blue. The numbers of the yard stand here once, and each figure that draws them
takes them from here.
"""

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

YEAR = 365 * 86400.0                      # s
SPEED = 1.0e-4 * 5 / 1000 / 0.30 * YEAR   # m in a year, ex:wst-walk
KD = 4e-4 * 10**2.4                       # L/kg, ex:wst-slower
SLOWER = 1 + 1.85 * KD / 0.30
DDT = 1 + 1.85 * 3000 / 0.30
SAND, CLAY = "#E8CFA0", "#A8937E"
IRON = "#475569"
assert round(SPEED) == 53 and round(SLOWER, 2) == 1.62 and round(DDT, -2) == 18500

__all__ = [
    "AIR", "BACK", "BLUE", "CLAY", "COMPUTED", "DDT", "FILL", "FINE", "FULL", "GREY", "INK", "IRON", "KD", "LIFE", "SAND", "SKY",
    "SLOWER", "SOIL", "SPEED", "STUFF", "WATER", "WET", "YEAR", "Ladder", "Plot", "arrow", "bubble", "card", "dots", "drop", "figure",
    "formula", "grains", "ground", "hill", "house", "lines", "math", "np", "number", "page", "person", "plume", "powers", "room", "rows",
    "sign", "spread", "sun", "ten", "tint", "tree", "views", "well", "words",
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


def grains(c, x0, y0, x1, y1, r=0.42, seed=1, water=True, color="#C9A66B", n=0):
    """Round grains in a frame that do not touch each other, with water between them. Gives the middles and the radii."""
    rng = np.random.default_rng(seed)
    if water:
        room(c, x0, y0, x1, y1, WET, None)
    out = []
    for size in (r, 0.72 * r, 0.5 * r):
        for _ in range(900):
            x, y = rng.uniform(x0 + size + 0.03, x1 - size - 0.03), rng.uniform(y0 + size + 0.03, y1 - size - 0.03)
            if all(math.hypot(x - a, y - b) > size + s + 0.09 for a, b, s in out):
                out.append((x, y, size))
    for x, y, s in out:
        c.circle((x, y), s, color="#92703A", fill=tint(color, 0.35), width=0.8)
    return out


def powers(p, lo, hi, step=1, plain=False, left=True):
    """The upright axis of a Plot whose numbers are logarithms: ticks from 10^lo to 10^hi."""
    x0, _, x1, _ = p.frame
    for k in range(lo, hi + 1, step):
        v = p.at(0, k)[1]
        p.c.segment((x0 - 0.09, v), (x0, v), color=INK, width=0.6)
        p.c.segment((x0, v), (x1, v), color=tint(GREY, 0.75), width=0.5, layer=BACK)
        words(p.c, x0 - 0.16, v, str(10**k) if plain and k >= 0 else ten(k), size=FINE, pos="left")


def plume(c, x, y, long, wide, color=STUFF, k=0.55):
    """A tongue from the source at (x, y) to the right, long and wide in centimetres."""
    t = np.linspace(0, 1, 60)
    h = wide / 2 * np.sin(np.pi * np.clip(0.06 + 0.94 * t, 0, 1) ** 0.62) ** 0.7
    top = [(x + long * a, y + b) for a, b in zip(t, h, strict=True)]
    low = [(x + long * a, y - b) for a, b in zip(t[::-1], h[::-1], strict=True)]
    c.polygon(top + low, fill=tint(color, k), color=color, width=0.7, layer=FILL)


def tree(c, x, y, s=1.0, bare=False):
    """A slim poplar that stands on (x, y), 2.6 s high."""
    c.segment((x, y), (x, y + 1.0 * s), color="#78350F", width=2.2 * s)
    if not bare:
        t = np.linspace(0, 2 * np.pi, 40)
        c.polygon([(x + 0.36 * s * math.sin(a), y + 1.6 * s - 0.95 * s * math.cos(a)) for a in t], fill=tint(LIFE, 0.35), color=LIFE, width=0.9)


def well(c, x, y, down, s=1.0):
    """A pipe from a small roof at (x, y) down to y - down, with slots at its end."""
    c.polygon([(x - 0.07 * s, y), (x + 0.07 * s, y), (x + 0.07 * s, y - down), (x - 0.07 * s, y - down)], fill="white", color=INK, width=0.8)
    for k in range(4):
        v = y - down + 0.1 + 0.14 * k
        c.segment((x - 0.07 * s, v), (x + 0.07 * s, v), color=INK, width=0.7)
    c.polygon([(x - 0.26 * s, y), (x + 0.26 * s, y), (x + 0.26 * s, y + 0.3 * s), (x - 0.26 * s, y + 0.3 * s)], fill="#9CA3AF", color=INK, width=0.8)


def hill(c, x0, x1, y, high, cover=True, seed=3, bags=26):
    """A hill of waste on y between x0 and x1, with bags in it, and a cover with grass unless it is missing. Gives the height at x."""
    f = lambda x: y + high * max(0.0, 1 - abs((2 * x - x0 - x1) / (x1 - x0)) ** 3.2)
    xs = np.linspace(x0, x1, 50)
    c.polygon([(x0, y), *[(x, f(x)) for x in xs], (x1, y)], fill="#D6CDBF", color=None, layer=FILL)
    rng = np.random.default_rng(seed)
    n = 0
    while n < bags:
        x, v = rng.uniform(x0 + 0.2, x1 - 0.2), rng.uniform(y + 0.15, y + high)
        if v < f(x) - 0.3:
            ink = ("#64748B", "#A16207", "#94A3B8", "#7C8F5A")[n % 4]
            c.circle((x, v), 0.11, color=ink, fill=tint(ink, 0.4), width=0.6)
            n += 1
    if cover:
        c.path([(x, f(x)) for x in xs], color=LIFE, width=3.4)
    else:
        c.path([(x, f(x)) for x in xs], color="#8B7E6A", width=1.0)
    return f
