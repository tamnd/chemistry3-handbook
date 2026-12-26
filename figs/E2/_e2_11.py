"""Shared by the figures of E2, Chapter 11: half-lives as curves, atoms at their full size, a bag, a leaf, a book, a pair of scissors
for the enzyme, and the numbers of the chapter from its data sets.

A handle, the place where a molecule can be split, is marked with a pale stripe. A filled dot is measured, an open ring is invented
or computed, and a line is computed.
"""

import numpy as np
from _e2_01 import Plot, card, fish, ground, lines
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
    bubble,
    clock,
    dots,
    drop,
    figure,
    formula,
    math,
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
from chb import molecule
from chb.figlib import elements, models, molecules

FLUOR = "#4D7C0F"                         # a chain with fluorine, in drawings without real colours
WAALS = {"H": 1.20, "C": 1.70, "F": 1.47, "O": 1.52, "S": 1.80}                    # the radii of figs/E1/_e1_06_chain.py, with O and S

# PFAS in the blood of Ronneby: the median at the first test in ng/mL, the mean half-life in years, its range (li2018)
RONNEBY = {"PFOS": (345, 3.4, 3.1, 3.7), "PFHxS": (277, 5.3, 4.6, 6.0), "PFOA": (17.5, 2.7, 2.5, 2.9)}


def left(t, half):
    """The share that is left after the time t."""
    return 0.5 ** (np.asarray(t, float) / half)


def struck(c, x0, y0, x1, y1, color=STUFF):
    c.segment((x0, y0), (x1, y1), color=color, width=2.4)
    c.segment((x0, y1), (x1, y0), color=color, width=2.4)


def bulk(c, name, x, y, scale, turn=0.0, tilt=0.0):
    """The molecule structures/name.yaml with each atom at its full size, from the back to the front."""
    full, places = molecule.solid(molecules.structure(f"structures/{name}.yaml"))
    p = np.asarray(places, float)
    q = models.view(p - p.mean(axis=0), turn, tilt)
    for i in np.argsort(q[:, 2]):
        s = full.atoms[i].symbol
        elements.atom(c, (x + scale * q[i, 0], y + scale * q[i, 1]), s, scale * WAALS[s], "none")


def bag(c, x, y, s=1.0, word="", fill="#F3F4F6", torn=False):
    """A bag with two handles that stands on (x, y), 1.3 s wide and 1.5 s high."""
    w = 0.6 * s
    side = [(x - w, y), (x + w, y), (x + 1.06 * w, y + 1.0 * s), (x + 0.92 * w, y + 1.5 * s), (x + 0.55 * w, y + 1.5 * s), (x + 0.45 * w, y + 1.05 * s),
            (x - 0.45 * w, y + 1.05 * s), (x - 0.55 * w, y + 1.5 * s), (x - 0.92 * w, y + 1.5 * s), (x - 1.06 * w, y + 1.0 * s)]
    c.polygon(side, fill=fill, color=INK, width=1.0)
    if torn:
        c.polygon([(x - 0.3 * s, y + 0.75 * s), (x - 0.05 * s, y + 0.62 * s), (x + 0.2 * s, y + 0.7 * s), (x + 0.28 * s, y + 0.55 * s), (x, y + 0.42 * s), (x - 0.22 * s, y + 0.55 * s)],
                  fill="white", color=INK, width=0.7)
    if word:
        words(c, x, y + 0.5 * s, word, size=FINE)


def leaf(c, x, y, s=1.0, deg=30, color="#B45309", holes=False):
    """A leaf with its middle at (x, y), 1.6 s long. With holes only its ribs and a part of its blade are left."""
    a = math.radians(deg)
    at = lambda u, v: (x + s * (u * math.cos(a) - v * math.sin(a)), y + s * (u * math.sin(a) + v * math.cos(a)))
    t = np.linspace(0, 1, 30)
    rim = [(-0.8 + 1.6 * k, 0.36 * math.sin(math.pi * k) ** 0.9) for k in t]
    if not holes:
        c.polygon([at(u, v) for u, v in rim] + [at(u, -v) for u, v in rim[::-1]], fill=tint(color, 0.45), color=color, width=1.0)
    c.segment(at(-1.05, 0), at(0.8, 0), color=color, width=1.0)
    for u in (-0.45, -0.15, 0.15, 0.42):
        h = 0.36 * math.sin(math.pi * (u + 0.95) / 1.6) ** 0.9 * (0.7 if holes else 0.85)
        for k in (-1, 1):
            c.segment(at(u, 0), at(u + 0.18, k * h), color=color, width=0.7)


def tool(c, x, y, s=1.0, color=COMPUTED):
    """An enzyme: a round body with a pocket on its upper side. The pocket has its middle at (x, y)."""
    t = np.linspace(math.radians(128), math.radians(412), 60)
    body = [(x + 1.15 * s * math.cos(v), y - 0.62 * s + 0.86 * s * math.sin(v)) for v in t]
    pocket = [(x + 0.42 * s, y + 0.06 * s), (x + 0.42 * s, y - 0.34 * s), (x, y - 0.12 * s), (x - 0.42 * s, y - 0.34 * s), (x - 0.42 * s, y + 0.06 * s)]
    c.polygon(body + pocket, fill=tint(color, 0.6), color=color, width=1.3)


__all__ = ["AIR", "BACK", "BLUE", "COMPUTED", "FILL", "FINE", "FLUOR", "FULL", "GREY", "INK", "LIFE", "RONNEBY", "SKY", "SOIL", "STUFF", "WATER", "WET",
           "Ladder", "Plot", "bag", "bubble", "bulk", "card", "clock", "dots", "drop", "figure", "fish", "formula", "ground", "leaf", "left", "lines", "math",
           "models", "molecules", "np", "page", "person", "room", "rows", "sign", "spread", "struck", "sun", "ten", "tint", "tool", "words"]
