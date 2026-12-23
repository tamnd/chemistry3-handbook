"""Shared by the figures of O1, Chapter 12 "Radicals": the numbers of its two data tables, the kinds of hydrogen with one
colour each, molecules with their hydrogens marked by kind, and small tools for words, boxes and arrows.

    d = put(c, lambda cc, p: skeletal(cc, "propane", p, h=(1, 2, 3)), 0.5, 2.0)
    spots(c, d)                       # a light spot behind each hydrogen in the colour of its kind
"""

import csv
import math
import os

import numpy as np
from _o1 import CENTRE, IN, OUT, RIGHT, STRUT, WRONG, page, put, state, tint

from chb.figlib import molecules
from chb.figlib.tikz import FILL

KIND = {"primary": IN, "secondary": CENTRE, "tertiary": OUT}            # the kinds of C-H, always with a word or a letter too
CL, BR = "#3F7D20", "#9A3412"                                            # the two halogens
WARM = "#C98A2B"                                                         # rubber


def table(name, part):
    """The rows of a table of data/O1/."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "O1", name, "extract", part + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


STEPS = {r["halogen"]: {k: float(v) for k, v in r.items() if k != "halogen"} for r in table("halogen-heats", "steps")}
SHARES = table("halogen-shares", "shares")
CAL = 4.184
# Blanksby and Ellison 2003, Tables 1 and 2, in kcal/mol as printed: the first partner is methyl or hydrogen
PAPER = {"ethane C-C": 90.1, "propane C-C": 89.0, "2-methylpropane C-C": 88.6, "propene C-C": 101.4, "toluene C-C": 103.5,
         "methyl-H": 104.99, "primary-H": 101.1, "secondary-H": 98.6, "tertiary-H": 96.5, "allylic-H": 88.8, "benzylic-H": 89.8,
         "vinyl-H": 110.7, "phenyl-H": 112.9}
KJ = {k: round(CAL * v) for k, v in PAPER.items()}
RATE = {"chlorine": {"primary": 1.0, "secondary": 3.8, "tertiary": 5.0}}


def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def mol(name):
    return molecules.structure(f"structures/{name}.yaml")


def skeletal(c, name, at=(0, 0), **kw):
    return molecules.skeletal(c, mol(name), at, **kw)


def hydrogens(d, kind=False):
    """The hydrogens of a drawing as (index from 0, index of the carbon, kind of the carbon)."""
    out = []
    for i, a in enumerate(d.mol.atoms):
        if a.symbol == "H":
            j = d.mol._near(i)[0]
            n = sum(d.mol.atoms[k].symbol == "C" for k in d.mol._near(j))
            out.append((i, j, {0: "methyl", 1: "primary", 2: "secondary", 3: "tertiary"}[n]))
    return out


def spots(c, d, only=None, r=0.21, k=0.72, colours=KIND):
    for i, _, kind in hydrogens(d):
        if kind in colours and (only is None or kind in only):
            c.circle(d.at[i], r, n=36, fill=tint(colours[kind], k), color=None, layer=FILL)


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def under(c, d, text, drop=0.45, colour="mutedtext"):
    x0, y0, x1, _ = d.box
    words(c, (x0 + x1) / 2, y0 - drop, text, colour)


def way(c, x, y, length=0.9, colour="ink", width=0.8):
    c.path([(x, y), (x + length, y)], color=colour, width=width, arrow="->")
    return x + length


def arrow(c, p, q, colour="ink", width=0.9):
    c.path([p, q], color=colour, width=width, arrow="->")


def arc(c, p, r, a, b, colour="ink", width=1.6, tip=True):
    """An arc round p from the angle a to the angle b, in degrees, with a tip at its end."""
    t = np.radians(np.linspace(a, b, 60))
    c.path([(p[0] + r * math.cos(u), p[1] + r * math.sin(u)) for u in t], color=colour, width=width, arrow="->" if tip else None)


def mark(c, p, colour, r=0.36, k=0.8):
    c.circle(p, r, n=48, fill=tint(colour, k), color=None, layer=FILL)


def ring(c, p, r=0.24, colour="accent", width=1.1, dash="solid"):
    c.circle(p, r, color=colour, width=width, dash=dash, n=60)


def bubble(c, x0, y0, x1, y1, lines, colour, line=0.42):
    c.rounded_rect(x0, y0, x1, y1, 0.1, fill=tint(colour, 0.9), color=colour, width=0.8)
    for k, t in enumerate(lines):
        words(c, (x0 + x1) / 2, (y0 + y1) / 2 + line * ((len(lines) - 1) / 2 - k), t)


def atom(c, x, y, r, text, colour, dot=None, ink="white"):
    """A ball with its letters. dot is the angle in degrees of its single electron."""
    c.circle((x, y), r, fill=colour, color="ink", width=0.7)
    if text:
        c.label((x, y), r"\mathrm{%s}" % text, pos="center", color=ink)
    if dot is not None:
        a = math.radians(dot)
        c.circle((x + (r + 0.13) * math.cos(a), y + (r + 0.13) * math.sin(a)), 0.065, fill="ink", color=None)


def shares(numbers, rates):
    """The derivation of the chapter: the share of each kind is its number times its rate, over the sum."""
    parts = [n * s for n, s in zip(numbers, rates, strict=True)]
    return [100 * p / sum(parts) for p in parts]


__all__ = ["BR", "CENTRE", "CL", "IN", "KIND", "KJ", "OUT", "RATE", "RIGHT", "SHARES", "STEPS", "WARM", "WRONG", "arc", "arrow", "atom", "bubble",
           "hydrogens", "mark", "mol", "page", "put", "ring", "shares", "skeletal", "spots", "state", "step", "table", "tint", "under", "way", "words"]
