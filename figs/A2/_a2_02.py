"""Shared by the figures of A2, Chapter 2: the records of Empa, molecules as balls that touch, ions with their plus, steel
bottles, the four gases of the opening, and the race.

    for at, height in record("PROPANE", 3): ...          peaks of the data set, with 100 for the tallest
    balls(c, "propane", 3, 2, 0.4)                       the whole molecule; only=(0, 1) draws two of its heavy atoms with their hydrogen
"""

import math
import re
from pathlib import Path

import numpy as np
from _a2 import GREY, MASS, OUT, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_numbers import exact, pattern, unsaturation
from _a2_spectra import Sheet, mass

from chb import molecule as mo
from chb.figlib import FULL, figure, molecules
from chb.figlib import chem as ch
from chb.figlib import elements, models

WIDE = 13.46
STEEL, INK, PALE = "#94A3B8", "#1F2328", "#D6B08C"
DATA = Path(__file__).resolve().parents[2] / "data/A2/empa-ei/extract"
GASES = (("carbon dioxide", "CO2", "carbon-dioxide"), ("dinitrogen monoxide", "N2O", "dinitrogen-monoxide"),
         ("ethanal", "C2H4O", "ethanal"), ("propane", "C3H8", "propane"))
CHARGE, UNIT = 1.602177e-19, 1.660539e-27


def record(name, least=0.0):
    """The peaks of a record as pairs (m/z, percent of the tallest) with at least `least` percent."""
    text = (DATA / f"MSBNK-Empa_Air_Pollution-EAP__{name}.txt").read_text(encoding="utf-8")
    rows = [r.split() for r in text.split("PK$PEAK:")[1].splitlines()[1:] if r.startswith("  ")]
    most = max(float(r[1]) for r in rows)
    return [(float(r[0]), 100 * float(r[1]) / most) for r in rows if 100 * float(r[1]) / most >= least]


def tex(name, charge=""):
    """A formula for text in a figure: C3H8 with its small numbers."""
    return re.sub(r"(\d+)", r"$_{\1}$", name) + (f"$^{{{charge}}}$" if charge else "")


def flight(mz, volts=3000.0, metres=1.0):
    """The time of flight in microseconds."""
    return 1e6 * metres * math.sqrt(mz * UNIT / (2 * CHARGE * volts))


def balls(c, name, x, y, s=0.4, turn=0.0, tilt=0.0, only=None, spin=0.0):
    """The molecule of structures/name.yaml as balls that touch, with its middle at (x, y). s is the length of an angstrom in
    centimetres. only keeps some of the heavy atoms, by their numbers in the record, with the hydrogen atoms on them. spin turns
    the picture in the plane of the page. The balls show the kind of the atom and not its true size."""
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


def plus(c, x, y, r=0.17, minus=False, colour=INK):
    """A round badge with a plus or a minus."""
    c.circle((x, y), r, n=40, fill="white", color=colour, width=1.0)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=colour, width=1.3)
    if not minus:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=colour, width=1.3)


def electron(c, x, y, r=0.13):
    plus(c, x, y, r, minus=True)


def bottle(c, x, y, w, h):
    """A steel bottle for gas that stands on y, closed, with a cap over its valve. Gives the height of its shoulder."""
    n, s = 0.16 * w, y + 0.8 * h
    pts = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, s)]
    pts += [(x + n + (w / 2 - n) * math.cos(t), s + 0.11 * h * math.sin(t)) for t in np.linspace(0, math.pi / 2, 14)[1:]]
    pts += [(x - n - (w / 2 - n) * math.sin(t), s + 0.11 * h * math.cos(t)) for t in np.linspace(0, math.pi / 2, 14)]
    c.rounded_rect(x - 1.5 * n, s + 0.1 * h, x + 1.5 * n, y + h, 0.06, color="ink", width=0.9, fill="#64748B")
    c.polygon(pts, color="ink", width=0.9, fill=STEEL)
    c.polygon([(x - 0.4 * w, y + 0.05 * h), (x - 0.29 * w, y + 0.05 * h), (x - 0.29 * w, s), (x - 0.4 * w, s)], color=None, fill="#CBD5E1")
    return s


def hills(ions, resolving, at):
    """The height of the picture at the mass `at`: equal hills over the ions, m / resolving wide at half height."""
    return sum(h * math.exp(-4 * math.log(2) * ((at - m) * resolving / m) ** 2) for m, h in ions)


def curve(c, s, ions, resolving, top=1.0, most=None, colour=MASS, n=500, width=1.4):
    """The hills on the sheet s, filled. Gives the tallest height."""
    lo, hi = min(s.left, s.right), max(s.left, s.right)
    xs = [lo + (hi - lo) * k / n for k in range(n + 1)]
    ys = [hills(ions, resolving, x) for x in xs]
    tall = max(ys)
    pts = [(s.x(x), s.y(top * y / (most or tall))) for x, y in zip(xs, ys, strict=True)]
    c.region([(s.x(lo), s.y(0)), *pts, (s.x(hi), s.y(0))], color=colour, k=0.8)
    c.path(pts, color=colour, width=width)
    return tall


def formulas(number, nitrogen=4, oxygen=8, whole=False):
    """All formulas of C, H, N and O with this whole number that can be a molecule or a piece of one, as pairs (mass of the ion,
    formula), in the order of their mass."""
    out = []
    for o in range(oxygen + 1):
        for n in range(nitrogen + 1):
            for k in range(1, (number - 16 * o - 14 * n) // 12 + 1 if number > 16 * o + 14 * n else 0):
                h = number - 16 * o - 14 * n - 12 * k
                if h < 0:
                    continue
                name = "".join(a + (str(m) if m > 1 else "") for a, m in (("C", k), ("H", h), ("N", n), ("O", o)) if m)
                d = unsaturation(name)
                if d >= -0.5 and (d == int(d) and d >= 0 if whole else True):
                    out.append((exact(name, True), name))
    return sorted(out)


__all__ = ["FULL", "GASES", "GREY", "INK", "MASS", "OUT", "PALE", "RIGHT", "STEEL", "STRUT", "Sheet", "WIDE", "WRONG", "balls",
           "bottle", "ch", "cross", "curve", "electron", "exact", "figure", "flight", "formulas", "hills", "hook", "mass", "math",
           "molecules", "page", "pattern", "plus", "record", "sign", "strip", "tex", "tint", "unsaturation"]
