"""Shared by the figures of O1, Chapter 13 "Alcohols, Ethers and Epoxides": the steps from their records, molecules from
theirs, and the few signs that many of the pictures have in common.

    d, at = state(c, step("ethoxide-and-bromomethane"), 1, 0.4, 2.0)      # at(3) is the place of the atom 3 of the record
    m = shape(c, "cyclohexanol", 5, 2.0)                                  # with its middle at (5, 2)
"""

import csv
import math
import os
from dataclasses import replace

import numpy as np
from _o1 import CENTRE, IN, OUT, POOR, RICH, RIGHT, STRUT, WRONG, bent, cross, hook, page, put, state, tint
from _o1_numbers import FORMATION, PKA

from chb.figlib import molecules
from chb.figlib.tikz import FILL, Canvas

HAND, TURNED = IN, "#BE123C"                 # the first hand and the turned one, as in Chapter 8
OXYGEN = "#C8102E"


def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, rows, colour="ink", pos="center", leading=0.42):
    """Words on more than one line, with their middle at the height y."""
    for k, t in enumerate(rows):
        words(c, x, y + leading * ((len(rows) - 1) / 2 - k), t, colour, pos)


def shape(c, name, x, y, **kw):
    """The skeletal formula of a record with its middle at (x, y). turn is not there: the record has the turn."""
    mol = record(name)
    b = molecules.skeletal(Canvas(), mol, **kw).box
    return molecules.skeletal(c, mol, at=(x - (b[0] + b[2]) / 2, y - (b[1] + b[3]) / 2), **kw)


def aim(c, mol, a, p, b, deg, flip=False, **kw):
    """The skeletal formula turned on the page, with the atom a at the point p and the atom b in the direction deg from it (numbers from
    1). flip takes the mirror picture of the page; it is only for a molecule without a hand. Gives the drawing."""
    if flip and any("@" in s for s in mol.smiles):
        raise ValueError(f"{mol.smiles} has a hand, and a flip would change it")
    xy = np.asarray(mol.xy, float) * ((1, -1) if flip else (1, 1))
    v = xy[b - 1] - xy[a - 1]
    t = math.radians(deg) - math.atan2(v[1], v[0])
    m = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]])
    xy = xy @ m.T
    bond = kw.get("bond", molecules.BOND)
    return molecules.skeletal(c, replace(mol, xy=[tuple(q) for q in xy]), at=np.asarray(p, float) + bond * (xy[0] - xy[a - 1]), **kw)


def way(c, x, y, length=0.9, colour="ink", above="", below=""):
    """The arrow of a reaction, with its left end at x."""
    c.path([(x, y), (x + length, y)], color=colour, width=0.9, arrow="->")
    if above:
        words(c, x + length / 2, y + 0.3, above)
    if below:
        words(c, x + length / 2, y - 0.3, below)
    return x + length


def arrow(c, p, q, colour="ink", width=1.0, dash="solid"):
    c.path([p, q], color=colour, width=width, arrow="->", dash=dash)


def mark(c, p, colour, r=0.3, k=0.8):
    """A light spot behind an atom, in the colour of its part."""
    c.circle(p, r, n=48, fill=tint(colour, k), color=None, layer=FILL)


def ring(c, p, r=0.24, colour="accent", width=1.1, dash="solid"):
    c.circle(p, r, color=colour, width=width, dash=dash, n=60)


def ball(c, p, r, colour, text="", ink="white", edge="ink", width=0.6):
    c.circle(p, r, fill=colour, color=edge, width=width, n=48)
    if text:
        c.text(p, text, color=ink)


def panel(c, x0, y0, x1, y1, colour="muted", k=0.93, width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, fill=tint(colour, k), color=colour, width=width, layer=FILL)


def signs(c, p, sign, colour="ink", r=0.09, width=1.2):
    """A plus or a minus that is drawn, for places where a letter would be too small."""
    x, y = p
    c.segment((x - r, y), (x + r, y), color=colour, width=width)
    if sign == "+":
        c.segment((x, y - r), (x, y + r), color=colour, width=width)


def star(c, p, parts, bond=0.95, colour="ink", said="C"):
    """An atom at p with all its neighbours in letters: parts are (direction in degrees, TeX of the group, number of lines, colour) and, when
    wanted, the shift of the letters to the right, for a group with more than one letter. Gives the places of the groups."""
    p = np.asarray(p, float)
    c.text(p, f"$\\mathrm{{{said}}}$", color=colour)
    out = []
    for deg, tex, order, ink, *shift in parts:
        u = np.array([math.cos(math.radians(deg)), math.sin(math.radians(deg))])
        n = np.array([-u[1], u[0]])
        q = p + bond * u
        for s in {1: (0,), 2: (-0.055, 0.055)}[order]:
            c.segment(p + 0.21 * u + s * n, q - 0.21 * u + s * n, color="ink", width=0.9)
        c.text(q + ((shift[0] if shift else 0), 0), f"$\\mathrm{{{tex}}}$", color=ink)
        out.append(q)
    return out


def boiling():
    """{name: kelvin} from data/O1/boiling-o1/."""
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "..", "..", "data", "O1", "boiling-o1", "extract", "boiling.csv"), encoding="utf-8") as f:
        return {r["substance"]: float(r["kelvin"]) for r in csv.DictReader(f)}


def mass(name):
    """The molar mass of a record in g/mol."""
    weight = {"C": 12.011, "H": 1.008, "O": 15.999, "Br": 79.904, "Cl": 35.45}
    return sum(weight[s] * n for s, n in record(name).counts.items())


__all__ = ["CENTRE", "Canvas", "FILL", "FORMATION", "HAND", "IN", "OUT", "OXYGEN", "PKA", "POOR", "RICH", "RIGHT", "STRUT", "TURNED", "WRONG", "aim", "arrow", "ball",
           "bent", "boiling", "cross", "hook", "lines", "mark", "mass", "molecules", "np", "page", "panel", "put", "record", "ring", "shape",
           "signs", "star", "state", "step", "tint", "way", "words"]
