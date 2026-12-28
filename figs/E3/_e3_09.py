"""Shared by the figures of E3, Chapter 9: the colours of the three witnesses, a head cut from the side, faces, walls of cells with
channels and pockets, and the numbers of the data set odour-thresholds."""

import csv
import math

import numpy as np
from _e3 import (
    FAT,
    FAT_LIGHT,
    GREY,
    INK,
    PROTEIN,
    SUGAR,
    WATER,
    drop,
    hexagon,
    page,
    tint,
    words,
    zigzag,
)
from _e3_07 import (
    FULL,
    H,
    W,
    atom,
    bent,
    bond,
    cross,
    dashed,
    dot,
    draw,
    figure,
    graph,
    hook,
    lines,
    molecules,
    panel,
)
from _e3_plot import Plot
from chb.figlib import BACK, MARK
from chb.figlib.tikz import FILL

SMELL, TASTE, NERVE = "#7C3AED", "#BE123C", "#0F6868"       # the nose, the tongue, the nerve for heat and cold
SKIN, TONGUE, SLIME = "#FBE9DD", "#F4A7B4", "#BFD98A"
HOT, COLD = "#B91C1C", "#0369A1"
FINE = "footnotesize"


# ---------------------------------------------------------------------------------------------------- small things
def ball(c, x, y, r=0.09, color=SMELL, full=True, **kw):
    """A molecule of an odorant as a small ball. An open one belongs to an invented example."""
    c.circle((x, y), r, fill=color if full else "white", color=color, width=1.0, layer=kw.get("layer", MARK))


def ion(c, x, y, letters, color=INK, r=0.27):
    """An ion as a circle with its letters."""
    c.circle((x, y), r, fill=tint(color, 0.85), color=color, width=1.0, layer=MARK)
    c.text((x, y), rf"$\mathrm{{{letters}}}$", pos="center", gap=0, color=color, size=FINE)


def smooth(points, closed=False, n=8):
    """A curve through the points without corners (Catmull and Rom)."""
    p = [np.array(q, float) for q in points]
    p = [p[-1], *p, p[0], p[1]] if closed else [2 * p[0] - p[1], *p, 2 * p[-1] - p[-2]]
    out = []
    for a, b, d, e in zip(p, p[1:], p[2:], p[3:], strict=False):
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(tuple(0.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3)))
    return out if closed else [*out, tuple(p[-2])]


def chip(c, x, y, text, color=INK, wide=None, high=0.46, fill=None, dash="solid"):
    """A word on a small card with its middle at (x, y)."""
    w = wide or 0.17 * len(text) + 0.35
    c.rounded_rect(x - w / 2, y - high / 2, x + w / 2, y + high / 2, 0.08, fill=fill or tint(color, 0.9), color=color, width=0.8, dash=dash)
    words(c, x, y, text, color=color)


# ------------------------------------------------------------------------------------------------------- the head
SKULL = [(4.5, 0.0), (4.45, 1.0), (4.75, 2.2), (5.25, 3.3), (5.3, 4.6), (4.6, 5.75), (3.2, 6.2), (1.8, 5.95), (0.95, 5.2), (0.78, 4.55),
         (0.42, 3.8), (0.02, 3.25), (0.08, 3.0), (0.42, 2.9), (0.52, 2.72), (0.34, 2.5), (0.42, 2.38), (0.44, 2.2), (0.36, 2.06), (0.52, 1.82), (0.46, 1.4), (0.75, 1.05),
         (1.5, 0.9), (2.25, 0.75), (2.45, 0.35), (2.45, 0.0)]
AIR_WAY = [(0.22, 2.97), (0.62, 3.55), (0.98, 4.3), (1.7, 4.68), (2.7, 4.45), (3.25, 3.7), (3.4, 2.5), (3.35, 1.2), (3.3, 0.0), (2.85, 0.0), (2.85, 1.0), (2.8, 1.75), (2.62, 2.05),
           (2.1, 2.3), (1.4, 2.3), (0.8, 2.12), (0.4, 2.27), (0.8, 2.44), (1.5, 2.66), (2.2, 2.64), (2.72, 2.32), (2.86, 2.42), (2.66, 2.8), (2.1, 2.98), (1.3, 3.02), (0.66, 2.96)]
MOUTH = [(0.8, 2.12), (1.4, 2.3), (2.1, 2.3), (2.62, 2.05), (2.8, 1.6), (2.4, 1.15), (1.5, 1.15), (0.85, 1.5)]
PATCH = [(1.25, 4.5), (1.7, 4.68), (2.2, 4.6)]
BLOCK = [(0.3, 3.05), (0.62, 3.55), (0.98, 4.3), (1.7, 4.68), (2.7, 4.45), (3.15, 3.85), (2.75, 3.45), (1.9, 3.2), (1.2, 3.06), (0.66, 2.98)]


def head(c, x, y, k=1.0, cold=False):
    """A head cut from the side, with the lower left corner of its box at (x, y). It looks to the left. With a cold the upper nose is
    full. Gives the function that turns a place of the drawing into a place of the page."""
    def at(p):
        return (x + k * p[0], y + k * p[1])
    skull = smooth(SKULL)
    c.polygon([at(p) for p in skull], fill=SKIN, color=None, layer=BACK)
    c.path([at(p) for p in skull], color=INK, width=1.3)
    c.polygon([at(p) for p in smooth(AIR_WAY, True, 5)], fill="white", color=GREY, width=0.9, layer=FILL)
    c.polygon([at(p) for p in smooth(MOUTH, True, 5)], fill=TONGUE, color=TASTE, width=0.9, layer=FILL)
    if cold:
        c.polygon([at(p) for p in smooth(BLOCK, True, 5)], fill=SLIME, color="#6B8E23", width=0.9)
    patch = smooth(PATCH)
    c.path([at(p) for p in patch], color=NERVE, width=3.4)
    for p in patch[::5]:
        c.path([at(p), at((p[0] + 0.12, p[1] + 0.38)), at((2.5, 5.45))], color=NERVE, width=0.7)
    c.circle(at((2.6, 5.5)), 0.22 * k, fill=tint(NERVE, 0.7), color=NERVE, width=0.9)
    return at


def way(c, at, points, color=SMELL, width=1.8, dash="solid"):
    """A way of the air through the head as a smooth arrow."""
    c.path([at(p) for p in smooth(points)], color=color, width=width, dash=dash, arrow="->")


def face(c, x, y, r=0.85, ill=False):
    """A face from the front. The ill one has a red nose and a scarf."""
    if ill:
        c.rounded_rect(x - 0.85 * r, y - 1.32 * r, x + 0.85 * r, y - 0.82 * r, 0.12, fill=tint(COLD, 0.6), color=COLD, width=1.0)
    c.circle((x, y), r, fill=SKIN, color=INK, width=1.2)
    c.path([(x + r * math.cos(a), y + r * math.sin(a) + 0.05) for a in np.radians(range(25, 156, 5))], color=INK, width=4.0)
    for s in (-1, 1):
        if ill:
            c.segment((x + s * 0.34 * r - 0.1, y + 0.2 * r), (x + s * 0.34 * r + 0.1, y + 0.2 * r), color=INK, width=1.4)
        else:
            c.circle((x + s * 0.34 * r, y + 0.2 * r), 0.05, fill=INK, color=INK, width=0.8)
    c.circle((x, y - 0.1 * r), 0.13 if ill else 0.07, fill=HOT if ill else SKIN, color=HOT if ill else INK, width=0.9)
    bow = 0.0 if ill else 0.16
    c.path([(x + 0.3 * r * t, y - 0.45 * r - bow * r * (1 - t * t)) for t in np.linspace(-1, 1, 15)], color=INK, width=1.3)


def apple(c, x, y, r=0.32, bite=False):
    """An apple, whole or with a bite out of its right side."""
    a = np.linspace(0, 2 * math.pi, 60)
    c.polygon([(x + r * math.cos(t) * (1.08 - 0.1 * math.sin(t)), y + r * math.sin(t) - (0.12 * r if abs(math.cos(t)) < 0.25 and math.sin(t) > 0 else 0)) for t in a], fill=tint("#15803D", 0.55), color="#15803D", width=1.1)
    c.path([(x, y + 0.85 * r), (x + 0.12 * r, y + 1.5 * r)], color="#713F12", width=1.5)
    if bite:
        c.circle((x + 1.08 * r, y + 0.1 * r), 0.45 * r, fill=tint(GREY, 0.96), color=None, layer=MARK)


# ------------------------------------------------------------------------------------------- the wall of a cell
def wall(c, x0, x1, y, h=0.5, gaps=()):
    """The wall of a cell between the heights y and y + h, with a gap from a to b for each protein."""
    x, ends = x0, sorted(gaps)
    for a, b in [*ends, (x1, x1)]:
        c.polygon([(x, y), (a, y), (a, y + h), (x, y + h)], fill="#D7DBE0", color=None, layer=FILL)
        c.segment((x, y), (a, y), color=GREY, width=1.0)
        c.segment((x, y + h), (a, y + h), color=GREY, width=1.0)
        x = b


def channel(c, x, y, h=0.5, wide=0.95, hole=0.36, color=WATER, open=True):
    """A protein with a hole, in a wall between y and y + h."""
    for s in (-1, 1):
        a, b = x + s * hole / 2, x + s * wide / 2
        c.polygon(smooth([(a, y - 0.15), (b, y - 0.22), (b + s * 0.06, y + h / 2), (b, y + h + 0.22), (a, y + h + 0.15)], True, 4), fill=tint(color, 0.65), color=color, width=1.1)
    if not open:
        c.segment((x - hole / 2 - 0.05, y + h / 2), (x + hole / 2 + 0.05, y + h / 2), color=color, width=3.2)


def pocket(c, x, y, h=0.5, wide=1.3, color=SUGAR):
    """A protein with a pocket above, in a wall between y and y + h. Gives the place of a guest."""
    a = wide / 2
    c.polygon([(x - a, y - 0.35), (x + a, y - 0.35), (x + a, y + h + 0.6), (x + 0.3, y + h + 0.6), (x + 0.3, y + h + 0.32), (x + 0.15, y + h + 0.1), (x - 0.15, y + h + 0.1),
               (x - 0.3, y + h + 0.32), (x - 0.3, y + h + 0.6), (x - a, y + h + 0.6)], fill=tint(color, 0.7), color=color, width=1.1)
    return x, y + h + 0.42


# ------------------------------------------------------------------------------------------------------ the numbers
def table(name):
    """The rows of a table of the data set as dictionaries of numbers."""
    def number(t):
        try:
            return float(t)
        except ValueError:
            return t
    with open(f"data/E3/odour-thresholds/extract/{name}.csv", newline="", encoding="utf-8") as f:
        return [{k: number(v) for k, v in r.items()} for r in csv.DictReader(f)]


def powers(a, b):
    """The ticks of a scale of powers of ten and their words."""
    return list(range(a, b + 1)), [f"$10^{{{k}}}$" for k in range(a, b + 1)]


__all__ = [
    "BACK",
    "COLD",
    "FAT",
    "FAT_LIGHT",
    "FILL",
    "FINE",
    "FULL",
    "GREY",
    "HOT",
    "INK",
    "MARK",
    "NERVE",
    "PROTEIN",
    "SKIN",
    "SLIME",
    "SMELL",
    "SUGAR",
    "TASTE",
    "TONGUE",
    "WATER",
    "H",
    "Plot",
    "W",
    "apple",
    "atom",
    "ball",
    "bent",
    "bond",
    "channel",
    "chip",
    "cross",
    "dashed",
    "dot",
    "draw",
    "drop",
    "face",
    "figure",
    "graph",
    "head",
    "hexagon",
    "hook",
    "ion",
    "lines",
    "math",
    "molecules",
    "np",
    "page",
    "panel",
    "pocket",
    "powers",
    "smooth",
    "table",
    "tint",
    "wall",
    "way",
    "words",
    "zigzag",
]
