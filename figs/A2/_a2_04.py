"""Shared by the figures of A2, Chapter 4: the records of Empa, molecules from structures/ in the middle of a place, cuts, chains of
letters, and the marks of a piece.

    for at, height in record("N_HEXANE", 5): ...        peaks of the data set, with 100 for the tallest
    d = put(c, "butanal", 3, 2)                         the skeletal formula with its middle at (3, 2)
    cut(c, d.at[1], d.at[2])                            a dashed line through the middle of a bond

One colour each: the ion is in the colour of the mass (ION), and what leaves is red and dashed (LOST). SINGLE peaks are single
values from the NIST WebBook (linstrom2026).
"""

import copy
import math
import re
from pathlib import Path

import numpy as np
from _a2 import CARBON, GREY, INFRARED, MASS, OUT, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_numbers import exact, pattern, unsaturation
from _a2_spectra import Sheet, mass

from chb import molecule as mo
from chb.figlib import FULL, elements, figure, models, molecules

WIDE = 13.46
INK, CLAY, PAPER = "#1F2328", "#D6B08C", "#F8FAFC"
ION, LOST = MASS, "#BE123C"
DATA = Path(__file__).resolve().parents[2] / "data/A2/empa-ei/extract"
SINGLE = {
    "methyl butanoate": ((43, 100), (59, 26), (71, 55), (74, 77), (87, 19)),
    "2,2-dimethylbutane": ((43, 100), (57, 98), (71, 77)),
    "3-methylpentane": ((57, 100), (71, 6), (86, 3)),
    "2-methylpentane": ((42, 54), (43, 100), (57, 10), (71, 27), (86, 3)),
    "butanal": ((29, 54), (43, 79), (44, 100), (57, 26), (72, 73)),
    "pentan-3-one": ((29, 59), (57, 100), (86, 21)),
    "3-methylbutan-2-one": ((43, 100), (71, 6), (86, 21)),
    "butan-2-ol": ((29, 18), (31, 22), (43, 13), (45, 100), (59, 20)),
    "methyl propanoate": ((29, 100), (57, 84), (59, 31), (88, 50)),
    "3-hydroxybutan-2-one": ((43, 56), (45, 100), (88, 10)),
    "propylbenzene": ((91, 100), (92, 11), (105, 4), (120, 26))}


def record(name, least=0.0):
    """The peaks of a record as pairs (m/z, percent of the tallest) with at least `least` percent."""
    text = (DATA / f"MSBNK-Empa_Air_Pollution-EAP__{name}.txt").read_text(encoding="utf-8")
    rows = [r.split() for r in text.split("PK$PEAK:")[1].splitlines()[1:] if r.startswith("  ")]
    most = max(float(r[1]) for r in rows)
    return [(float(r[0]), 100 * float(r[1]) / most) for r in rows if 100 * float(r[1]) / most >= least]


def tex(name, charge=""):
    """A formula for text in a figure: C3H8 with its small numbers."""
    return re.sub(r"(\d+)", r"$_{\1}$", name) + (f"$^{{{charge}}}$" if charge else "")


def words(c, x, y, text, colour="ink", **kw):
    """Words with their middle at (x, y), on the line of their row."""
    c.text((x, y), STRUT + text, color=colour, **kw)


def shape(name, turn=0.0, flip=False):
    """The molecule of structures/name.yaml, turned in the plane of the page. flip draws it from the other side, for flat ones."""
    mol = copy.copy(molecules.structure(f"structures/{name}.yaml"))
    a = math.radians(turn)
    xy = np.asarray(mol.xy, float) * ((-1, 1) if flip else (1, 1))
    mol.xy = [(x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)) for x, y in xy]
    return mol


def put(c, name, x, y, bond=0.62, turn=0.0, flip=False, **kw):
    """The skeletal formula of a record with the middle of its atoms at (x, y)."""
    mol = shape(name, turn, flip)
    xy = np.asarray(mol.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, **kw)


def cut(c, p, q, r=0.42, colour=LOST, width=1.3, shift=0.5):
    """A dashed line across the bond from p to q, r long on each side. Gives its two ends."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    m, v = p + shift * (q - p), q - p
    n = np.array([-v[1], v[0]]) / np.linalg.norm(v)
    a, b = m - r * n, m + r * n
    c.segment(a, b, color=colour, width=width, dash="densely dashed")
    return a, b


def balls(c, name, x, y, s=0.4, turn=0.0, tilt=0.0, only=None, spin=0.0):
    """The molecule of structures/name.yaml as balls that touch, with its middle at (x, y). s is the length of an angstrom in
    centimetres. only keeps some of the heavy atoms, by their numbers in the record, with the hydrogen atoms on them."""
    c.fixed = 1.0
    full, xyz = mo.solid(molecules.structure(f"structures/{name}.yaml"))
    keep = set(range(len(full.atoms)))
    if only is not None:
        heavy = set(only)
        keep = heavy | {b.a if full.atoms[b.a].symbol == "H" else b.b for b in full.bonds
                        if (b.a in heavy and full.atoms[b.b].symbol == "H") or (b.b in heavy and full.atoms[b.a].symbol == "H")}
    keep = sorted(keep)
    at = models.view(np.asarray(xyz, float), turn, tilt)[keep]
    at = at - (at.max(axis=0) + at.min(axis=0)) / 2
    k = math.radians(spin)
    for i, (u, v, z) in sorted(zip(keep, at, strict=True), key=lambda p: p[1][2]):
        symbol = full.atoms[i].symbol
        elements.atom(c, (x + s * (u * math.cos(k) - v * math.sin(k)), y + s * (u * math.sin(k) + v * math.cos(k))), symbol,
                      s * (0.62 if symbol == "H" else 0.86), "none")


def plus(c, x, y, r=0.17, colour=INK):
    """A round badge with a plus."""
    c.circle((x, y), r, n=40, fill="white", color=colour, width=1.0)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=colour, width=1.3)
    c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=colour, width=1.3)


def dot(c, x, y, colour=INK, r=1.6):
    """One single electron."""
    c.point((x, y), color=colour, r=r)


def half(c, p, q, bend=0.5, colour=LOST, width=1.1):
    """A curved arrow with half a tip, for one electron. bend is its height as a part of its length, to the left when positive."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]])
    m = (p + q) / 2 + 2 * bend * n / 2
    pts = np.array([(1 - t) ** 2 * p + 2 * t * (1 - t) * m + t ** 2 * q for t in np.linspace(0, 1, 30)])
    molecules._tipped(c, pts, colour, width, half=True)


def count(c, d, numbers, r=0.27, colour="ink", lit=(), litcolour=ION):
    """Numbers beside atoms: numbers has the atom of the record and its number. Each stands where the bonds leave most room."""
    for atom, n in numbers.items():
        p = np.asarray(d.at[atom - 1], float)
        near = [b.b if b.a == atom - 1 else b.a for b in d.mol.bonds if atom - 1 in (b.a, b.b)]
        a = sorted(math.atan2(*(np.asarray(d.at[j]) - p)[::-1]) for j in near)
        gaps = [(b - q, (b + q) / 2) for q, b in zip(a, [*a[1:], a[0] + 2 * math.pi], strict=True)]
        g = max(gaps, key=lambda v: round(v[0], 2))[1]
        words(c, p[0] + r * math.cos(g), p[1] + r * math.sin(g), str(n), colour=litcolour if n in lit else colour, size="footnotesize")


def fence(c, s, groups, y, first=15, step=14, h=0.62, gap=0.0):
    """A straight chain that lies along the axis of the sheet s: each group is as wide as its mass, so the bond after n carbon atoms
    stands over the mass of the piece at its left. Gives the places of the bonds."""
    at, out = 0.0, []
    for k, name in enumerate(groups):
        wide = first if k in (0, len(groups) - 1) else step
        a, b = s.x(at), s.x(at + wide)
        c.rounded_rect(a + 0.05, y - h / 2, b - 0.05, y + h / 2, 0.1, color=GREY, width=0.8, fill=PAPER)
        words(c, (a + b) / 2, y, name)
        at += wide
        out.append(at)
    return out[:-1]


__all__ = ["CARBON", "CLAY", "FULL", "GREY", "INFRARED", "INK", "ION", "LOST", "MASS", "OUT", "PAPER", "PROTON", "RIGHT", "SINGLE",
           "STRUT", "Sheet", "WIDE", "WRONG", "balls", "count", "cross", "cut", "dot", "exact", "fence", "figure", "half", "hook", "mass", "math",
           "molecules", "np", "page", "pattern", "plus", "put", "record", "shape", "sign", "strip", "tex", "tint", "unsaturation", "words"]
