"""Shared by the figures of E2, Chapter 10: the numbers of the chapter from its data sets, atoms as balls with their letters, a tap,
a pipe with a skin, and a grain of rust.

The metal that a figure follows is red. In a drawing of atoms the balls have the colours of the elements and carry their letters.
"""

import math

import numpy as np
from _e2_01 import (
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
    SOIL,
    STUFF,
    WATER,
    Plot,
    card,
    drop,
    figure,
    fish,
    flow,
    ground,
    house,
    lines,
    page,
    sign,
    tap,
    tint,
    way,
    words,
)
from _e2_02 import SKY, WET, Ladder, bubble, cloud, person, rows, spread, ten
from _e2_05 import chimney, hills, smoke
from _e2_09 import box, glass, leaf, stone
from chb.figlib import elements

LEAD, PHOSPHATE, RUST = "#6B7280", "#B45309", "#9A3412"
MUD = "#8B6B4A"

ICE = [((int(r["first_year"]) + int(r["last_year"]) + 1) / 2, float(r["lead_ng_per_kg"])) for r in rows("E2/greenland-lead/extract/lead-in-ice.csv")]
BLOOD = [((int(r["first_year"]) + int(r["last_year"]) + 1) / 2, float(r["median_ug_dL"])) for r in rows("I1/blood-lead/extract/children.csv")]
FISH = (("scallop", 0.003), ("shrimp", 0.009), ("sardine", 0.013), ("salmon", 0.022), ("trout", 0.071), ("cod", 0.111), ("albacore tuna", 0.350), ("grouper", 0.448),
        ("shark", 0.979), ("swordfish", 0.995))


def atom(c, x, y, symbol, r=0.3, show="symbol", **kw):
    elements.atom(c, (x, y), symbol, r, show, **kw)


def bond(c, p, q, width=2.2, color=GREY, **kw):
    """A bond. Draw it before its atoms, so that they cover its ends."""
    c.segment(p, q, color=color, width=width, **kw)


def tetra(c, x, y, middle, r=0.3, long=0.8, turn=0.0, show="symbol"):
    """Four oxygen atoms round one atom, as a flat picture of a tetrahedron."""
    for a in (90, 200, 300, 345):
        t = math.radians(a + turn)
        k = 0.82 if a in (300, 345) else 1.0
        p = (x + k * long * math.cos(t), y + k * long * math.sin(t))
        bond(c, (x, y), p)
        atom(c, *p, "O", 0.8 * r, show)
    atom(c, x, y, middle, r, show)


def cross_out(c, x0, y0, x1, y1, color=STUFF):
    c.segment((x0, y0), (x1, y1), color=color, width=2.4)
    c.segment((x0, y1), (x1, y0), color=color, width=2.4)


def cat(c, x, y, s=0.5, color=INK):
    """A cat that sits on (x, y) and looks at the reader, about 2 s high."""
    a = np.linspace(0, 2 * math.pi, 50)
    c.polygon([(x + 0.5 * s * math.cos(t), y + 0.55 * s + 0.55 * s * math.sin(t)) for t in a], color=color, fill="#D1D5DB", width=1.0)
    c.path([(x + 0.42 * s, y + 0.25 * s), (x + 0.85 * s, y + 0.2 * s), (x + 0.9 * s, y + 0.75 * s)], color=color, width=1.6)
    for k in (-1, 1):
        c.polygon([(x + k * 0.32 * s, y + 1.45 * s), (x + k * 0.36 * s, y + 1.95 * s), (x + k * 0.05 * s, y + 1.65 * s)], color=color, fill="#D1D5DB", width=1.0)
    c.circle((x, y + 1.32 * s), 0.38 * s, color=color, fill="#D1D5DB", width=1.0)
    for k in (-1, 1):
        c.point((x + k * 0.14 * s, y + 1.38 * s), color=color, r=0.9)


def shell(c, x, y, s=0.3, color=LIFE):
    """A mussel, 2 s wide."""
    a = np.linspace(0, math.pi, 30)
    c.polygon([(x - s * math.cos(t), y + 0.75 * s * math.sin(t) ** 0.7) for t in a] + [(x, y - 0.35 * s)], color=color, fill=tint(color, 0.55), width=1.0)
    for k in (-0.5, 0, 0.5):
        c.segment((x, y - 0.3 * s), (x + k * s, y + 0.6 * s), color=color, width=0.6)


def boat(c, x, y, s=0.5):
    c.polygon([(x - 1.1 * s, y + 0.35 * s), (x + 1.1 * s, y + 0.35 * s), (x + 0.75 * s, y - 0.15 * s), (x - 0.75 * s, y - 0.15 * s)], color=INK, fill="#D6B48A", width=1.0)
    c.segment((x, y + 0.35 * s), (x, y + 1.5 * s), color=INK, width=1.1)


def pump(c, x, y, s=0.6, mark=None):
    """A pump over a well that stands on (x, y). mark is the colour of its head."""
    c.polygon([(x - 0.14 * s, y), (x + 0.14 * s, y), (x + 0.14 * s, y + 1.1 * s), (x - 0.14 * s, y + 1.1 * s)], color=INK, fill=mark or "#9CA3AF", width=0.9)
    c.path([(x + 0.14 * s, y + 0.75 * s), (x + 0.5 * s, y + 0.75 * s), (x + 0.5 * s, y + 0.58 * s)], color=INK, width=2.0)
    c.path([(x, y + 1.1 * s), (x, y + 1.25 * s), (x - 0.75 * s, y + 0.95 * s)], color=INK, width=2.0)


__all__ = ["AIR", "BACK", "BLOOD", "BLUE", "COMPUTED", "FILL", "FINE", "FISH", "FULL", "GREY", "ICE", "INK", "LEAD", "LIFE", "Ladder", "MUD", "PHOSPHATE", "Plot", "RUST", "SKY",
           "SOIL", "STUFF", "WATER", "WET", "atom", "boat", "bond", "box", "bubble", "card", "cat", "chimney", "cloud", "cross_out", "drop", "elements", "figure", "fish",
           "flow", "glass", "ground", "hills", "house", "leaf", "lines", "math", "np", "page", "person", "pump", "rows", "shell", "sign", "smoke", "spread", "stone", "tap",
           "ten", "tetra", "tint", "way", "words"]
