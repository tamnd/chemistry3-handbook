"""Shared by the figures of B1, Chapter 6: the binding curve, the pressures and the half pressures of the chapter, a frame for a curve,
the sketches of a molecule with four seats, and the atoms of three crystals.

    y = load(5.3)                            # blood: half pressure 3.55 kPa, Hill number 2.7
    y = load(5.3, MYO, 1)                    # one seat
    f = frame(c, 1.6, 1.1, 7.0, 4.2)         # Y against p, in centimetres (_b1.page)
    four(c, 3.0, 2.0, 0.5, 2, True)          # four seats, two of them taken, the shape with the firm hold
    atoms("2DN1", "A", 0)                    # the haem of the first chain, with its histidine

Sources of the numbers: Boning 2023 (blood), Seiyama 2006 (myoglobin), data/B1/haemoglobin-two-shapes (2DN2, 2DN1, 1MBO).
"""

import csv
import math
from functools import cache
from pathlib import Path

import numpy as np
from _b1 import STRUT, tint
from chb.figlib import physics as ph

LUNG, REST, WORK = 13.3, 5.3, 2.7            # kPa
P50, HILL, MYO = 3.55, 2.7, 0.31             # kPa, no unit, kPa
BRIGHT, DARK, IRON = "#C81E1E", "#6B1D3A", "#C2410C"          # with oxygen, without it, the iron
BLOOD, STORE, LAZY = "#BE123C", "#0F6868", "#6B7280"          # the curve of blood, of myoglobin, of one seat
ALPHA, BETA, BLUE = "#2AA198", "#1E3A5F", "#1D4ED8"           # the chains; a nitrogen atom
DATA = Path(__file__).resolve().parents[2] / "data/B1/haemoglobin-two-shapes/extract"


def load(p, half=P50, n=HILL):
    """The share of taken seats at the pressure p."""
    return p ** n / (p ** n + half ** n)


for _p, _y in ((LUNG, 0.973), (REST, 0.747), (WORK, 0.323)):
    assert abs(load(_p) - _y) < 6e-4


def frame(c, x, y, w, h, top=14.0, xticks=(0, 2, 4, 6, 8, 10, 12, 14), words=True):
    """The axes of a binding curve: Y from 0 to 1 against the pressure in kPa, in the box of w by h with its corner at (x, y)."""
    f = ph.Frame(c, (0, top), (0, 1), box=(x, y, x + w, y + h))
    f.axes("p" if words else "", "Y" if words else "", "kPa" if words else "", "", xticks=xticks, yticks=(0, 0.25, 0.5, 0.75, 1), yticklabels=("0", "", "0.5", "", "1"))
    return f


def curve(c, f, half=P50, n=HILL, colour=BLOOD, end=None, start=0.0, **kw):
    """The binding curve in the frame f."""
    kw.setdefault("width", 1.7)
    c.path(f.fn(lambda p: load(p, half, n) if p > 0 else 0.0, start, end), color=colour, **kw)


def dot(c, p, colour="ink", r=0.075):
    c.circle(p, r, fill=colour, color="white", width=0.5)


def words(c, p, text, pos="right", colour="mutedtext", **kw):
    kw.setdefault("gap", 2)
    c.text(p, STRUT + text, pos=pos, color=colour, **kw)


def four(c, x, y, s, guests, firm):
    """A molecule with four seats, 2 s wide: squares for the loose shape, circles for the firm one. guests is the number of taken seats, or
    a list of the taken ones. firm is True, False or a list of the firm seats."""
    taken = range(guests) if isinstance(guests, int) else guests
    round_ones = range(4 if firm else 0) if isinstance(firm, bool) else firm
    for k, (dx, dy) in enumerate(((-1, 1), (1, 1), (-1, -1), (1, -1))):
        q = (x + 0.5 * s * dx, y + 0.5 * s * dy)
        r = 0.47 * s
        colour = STORE if k in round_ones else "#B45309"
        if k in round_ones:
            c.circle(q, r, fill=tint(colour, 0.8), color=colour, width=1.0)
        else:
            c.polygon([(q[0] + r * a, q[1] + r * b) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], fill=tint(colour, 0.8), color=colour, width=1.0)
        c.circle(q, 0.2 * s, fill=BRIGHT if k in taken else "white", color=BRIGHT if k in taken else colour, width=0.7)


def side(c, x, y, s=1.0, guest=True, his=True, down=None, iron=IRON, names=True):
    """The seat from the side, drawn by hand: the ring as a line with its middle at (x, y), the iron, the histidine of the chain below it and
    the guest above it. s = 1 gives a ring of 2.4 cm. Without a guest the iron stands below the ring. Gives the place of the iron."""
    d = (0.0 if guest else 0.26) if down is None else down
    fe = (x, y - d * s)
    c.segment((x - 1.2 * s, y), (x + 1.2 * s, y), color="#9F1239", width=2.6)
    if his:
        c.segment(fe, (x, fe[1] - 0.72 * s), color="ink", width=1.4)
        ring = [(x + 0.32 * s * math.sin(t), fe[1] - 1.04 * s + 0.32 * s * math.cos(t)) for t in (2 * math.pi * k / 5 for k in range(5))]
        c.polygon(ring, color="ink", width=1.3, fill="white")
        c.circle(ring[0], 0.1 * s, fill=BLUE, color=None)
    if guest:
        o = (x, fe[1] + 0.7 * s)
        q = (o[0] + 0.45 * s, o[1] + 0.24 * s)
        c.segment(fe, o, color="ink", width=1.4)
        c.segment(o, q, color="ink", width=1.8)
        for p in (o, q):
            c.circle(p, 0.17 * s, fill=BRIGHT, color="white", width=0.6)
    c.circle(fe, 0.21 * s, fill=iron, color="white", width=0.6)
    if names:
        c.text((x - 0.24 * s, fe[1] - 0.3 * s), "Fe", pos="left", color=iron, gap=1)
        if his:
            c.text((x + 0.34 * s, fe[1] - 1.05 * s), "His", pos="right", color="mutedtext", gap=2)
    return fe


@cache
def table(name):
    with open(DATA / f"{name}.csv", encoding="utf-8") as f:
        return tuple((r["entry"], r["chain"], r["residue"], int(r["number"]), r["atom"], np.array([float(r[k]) for k in "xyz"])) for r in csv.DictReader(f))


def atoms(name, entry, chain=None, residue=None, number=None):
    """The atoms of a table as a list of (residue, number, atom, place)."""
    return [(r, n, a, p) for e, ch, r, n, a, p in table(name) if e == entry and chain in (None, ch) and residue in (None, r) and number in (None, n)]


def spot(name, entry, chain, atom, residue=None, number=None):
    """The place of one atom."""
    (one,) = [p for r, n, a, p in atoms(name, entry, chain, residue, number) if a == atom]
    return one


def haem_frame(entry, chain):
    """The middle of the four nitrogen atoms, and three directions: along the ring, along the ring, and up to the side of the oxygen."""
    four = [spot("near-iron", entry, chain, a, "HEM") for a in ("NA", "NB", "NC", "ND")]
    mid = np.mean(four, axis=0)
    a, b = four[0] - four[2], four[1] - four[3]
    up = np.cross(a, b)
    up /= np.linalg.norm(up)
    below = [p for r, n, at, p in atoms("near-iron", entry, chain, "HIS") if at == "NE2" and np.linalg.norm(p - mid) < 3.0]
    if np.dot(below[0] - mid, up) > 0:
        up = -up
    a = a - np.dot(a, up) * up
    a /= np.linalg.norm(a)
    return mid, a, np.cross(up, a), up


__all__ = ["ALPHA", "BETA", "BLOOD", "BLUE", "BRIGHT", "DARK", "HILL", "IRON", "LAZY", "LUNG", "MYO", "P50", "REST", "STORE", "WORK", "atoms", "curve", "dot", "four",
           "frame", "haem_frame", "load", "side", "spot", "table", "words"]
