"""Shared by the figures of O3, Chapter 4 "Acidity in Any Solvent": the numbers of data/O3/three-scales, a ruler of pKa, ladders with
their rungs, and small ions with their solvent molecules in space.

    pka("phenol"), pka("phenol", "dmso"), gas("phenol")     # 9.994, 18.0, (1462.0, 10.0)
    at = ruler(c, 0.6, 12.8, 1.0, -12, 24, 4)               # gives the function from a number to its x
    ladder(c, 3.0, 4.6, at, [("methanol", 15.5), ...])      # rungs with names that do not lie on each other
    cluster(c, ion("methoxide") + waters(...), (6, 3), 0.7) # molecules in space, mixed in depth

A ball has the colour of its element, as in all volumes.
"""

import csv
import math
import os

import numpy as np
from _o3 import GREY, IN, OUT, POOR, PT, RICH, STRUT, bent, cross, hook, model, page, put, tint
from _o3_numbers import THREE_PLACES

from chb import molecule as mole
from chb.figlib import BACK as UNDER
from chb.figlib import levels, models, molecules, particles

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = 8.314462618e-3 * 298.15 * math.log(10)             # kJ/mol for one unit of pKa at 298 K: 5.71
WATER, DMSO, GAS = "#1D4ED8", "#0F6868", "#6B4E8A"        # the three places
MINUS = RICH


def _rows(name):
    with open(os.path.join(HERE, "..", "..", "data", "O3", "three-scales", "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


_WATER = {r["acid"]: float(r["pKa"]) for r in _rows("water")}
_DMSO = {r["acid"]: float(r["pKa"]) for r in _rows("dmso")}
_GAS = {r["acid"]: (float(r["heat_kJ_per_mol"]), float(r["error"] or 0)) for r in _rows("gas")}
HALIDES = {r["halogen"]: {k: float(v) for k, v in r.items() if k != "halogen"} for r in _rows("halides")}
WATERS = {}
for _r in _rows("waters"):
    WATERS.setdefault(_r["ion"], []).append(float(_r["heat_kJ_per_mol"]))

LONG = {"tert-butanol": "2-methylpropan-2-ol", "trifluoroethanol": "2,2,2-trifluoroethanol"}
SHOW = {"tert-butanol": r"\textit{tert}-butanol"}


def pka(name, place="water"):
    return (_WATER if place == "water" else _DMSO)[LONG.get(name, name)]


def gas(name):
    return _GAS[LONG.get(name, name)]


for _n, (_w, _d, (_g, _e)) in THREE_PLACES.items():
    assert abs(pka(_n) - _w) < 0.06 and pka(_n, "dmso") == _d and abs(gas(_n)[0] - _g) < 0.6, _n


def show(name):
    return SHOW.get(name, name)


def num(v, digits=1):
    """A number with a real minus sign, in math."""
    return f"${v:.{digits}f}$"


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


# ------------------------------------------------------------------------------- rulers and ladders
def ruler(c, x0, x1, y, low, high, step, name=r"$\mathrm{p}K_\mathrm{a}$", below=True, numbers=True, colour="ink", first=None):
    """A level ruler with its numbers under it. Gives the function from a number to its place."""
    at = lambda v: x0 + (x1 - x0) * (v - low) / (high - low)
    c.segment((x0, y), (x1, y), color=colour, width=0.9)
    v = low if first is None else first
    while v <= high + 1e-9:
        c.segment((at(v), y), (at(v), y - 0.12), color=colour, width=0.8)
        if numbers:
            words(c, at(v), y - 0.38, f"${v:g}$", "mutedtext")
        v += step
    if name:
        words(c, (x0 + x1) / 2, y - 0.85, name)
    return at


def wall(c, x, y0, y1, side, colour="ink", depth=0.45):
    """A wall of a window at x: a thick line and a grey field on the side where the solvent hides the acids (-1 left, 1 right)."""
    c.polygon([(x, y0), (x + side * depth, y0), (x + side * depth, y1), (x, y1)], fill=tint(GREY, 0.75), color=None, layer=UNDER)
    c.segment((x, y0), (x, y1), color=colour, width=1.5)


def ladder(c, x0, x1, at, items, side="right", least=0.42, colour="ink", reach=0.28, value=None, width=1.5):
    """Rungs from x0 to x1 at the heights at(value). items are (name, value) or (name, value, colour). A name stands beside its rung;
    names that would meet move apart, and a thin line leads to each. value(v) gives the words of the number."""
    items = [(i + (colour,))[:3] for i in items]
    ys = levels.spread([at(v) for _, v, _ in items], least)
    for (name, v, ink), y in zip(items, ys, strict=True):
        c.segment((x0, at(v)), (x1, at(v)), color=ink, width=width)
        for s, text in ((1, name), (-1, value(v) if value else "")):
            s = s if side == "right" else -s
            if not text:
                continue
            p = x1 if s > 0 else x0
            c.path([(p + s * 0.04, at(v)), (p + s * (0.04 + reach), y)], color=tint(GREY, 0.35), width=0.6)
            words(c, p + s * (0.1 + reach), y, text, "ink" if ink == "ink" else ink, "right" if s > 0 else "left")


def upright(c, x, y0, y1, low, high, ticks=(), name="", colour="ink", fmt="{:g}"):
    """An upright axis with its numbers on the left. Gives the function from a number to its height."""
    at = lambda v: y0 + (y1 - y0) * (v - low) / (high - low)
    c.arrow((x, y0), (x, y1 + 0.25), color=colour, width=0.9)
    for v in ticks:
        c.segment((x, at(v)), (x - 0.1, at(v)), color=colour, width=0.8)
        words(c, x - 0.18, at(v), "$" + fmt.format(v) + "$", "mutedtext", "left")
    if name:
        words(c, x, y1 + 0.55, name)
    return at


def number_box(c, x, y, w, h, lines, colour=GREY, k=0.92, line=0.44, strong=False):
    lines = [lines] if isinstance(lines, str) else lines
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.3 if strong else 0.8, fill=tint(colour, k))
    for n, t in enumerate(lines):
        words(c, x, y + line * ((len(lines) - 1) / 2 - n), t)


# ------------------------------------------------------------------------------- molecules in space
OH, HOH = 0.958, math.radians(104.5)


def _unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def _square(u, spin):
    """A unit vector across u, turned by spin degrees."""
    a = np.cross(u, (0, 0, 1) if abs(u[2]) < 0.9 else (0, 1, 0))
    a = _unit(a)
    b = np.cross(u, a)
    s = math.radians(spin)
    return math.cos(s) * a + math.sin(s) * b


def _turned(p, a, b):
    """The points p after the shortest turn that brings the direction a to the direction b."""
    a, b = _unit(a), _unit(b)
    v, k = np.cross(a, b), float(a @ b)
    if k < -0.999999:
        w = _square(a, 0)
        return -p + 2 * np.outer(p @ w, w)
    m = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return p @ (np.eye(3) + m + m @ m / (1 + k)).T


def _spun(p, u, spin):
    u, s = _unit(u), math.radians(spin)
    return p * math.cos(s) + np.cross(u, p) * math.sin(s) + np.outer(p @ u, u) * (1 - math.cos(s))


def body(smiles, xyz):
    """A molecule with places that this module computes, for `cluster`."""
    return mole.molecule({"smiles": smiles, "space": {"xyz": np.asarray(xyz, float).tolist()}}), np.asarray(xyz, float)


_SULF = molecules.structure("structures/dimethyl-sulfoxide.yaml")


def water_to_minus(target, u, d=1.7, spin=0.0):
    """A water molecule that gives one hydrogen atom to the place `target`: H at the distance d along u. (molecule, places)"""
    target, u = np.asarray(target, float), _unit(u)
    h = target + d * u
    o = h + OH * u
    other = o + OH * (-math.cos(HOH) * u + math.sin(HOH) * _square(u, spin))
    return body("O", [o, h, other])


def water_to_plus(target, u, d=2.4, spin=0.0):
    """A water molecule that turns its oxygen atom to a cation at `target`."""
    target, u = np.asarray(target, float), _unit(u)
    o = target + d * u
    n = _square(u, spin)
    return body("O", [o] + [o + OH * (math.cos(HOH / 2) * u + s * math.sin(HOH / 2) * n) for s in (1, -1)])


def sulfoxide(target, u, d, oxygen_first=True, spin=0.0):
    """A molecule of dimethyl sulfoxide with its oxygen atom at the distance d from `target` along u, or with its sulfur atom there and the
    oxygen atom turned away."""
    p = places(_SULF)
    p = p - p[1]                                          # the sulfur atom at the origin; the oxygen atom is number 2
    u = _unit(u)
    p = _spun(_turned(p, p[2], -u if oxygen_first else u), u, spin)
    k = 2 if oxygen_first else 1
    return _SULF, p - p[k] + np.asarray(target, float) + d * u


def places(mol):
    """The places of all atoms of a record, the hydrogen atoms last, in angstroms."""
    return np.array(mole.solid(mol)[1], float)


def ball(symbol, p=(0, 0, 0)):
    return body(f"[{symbol}]", [p])


def methoxide():
    """The methoxide ion with its oxygen atom at the origin and its carbon atom under it."""
    out = [(0, -1.36, 0), (0, 0, 0)]
    for a in (90, 210, 330):
        out.append((1.03 * math.cos(math.radians(a)), -1.36 - 0.42, 1.03 * math.sin(math.radians(a))))
    return body("C[O-]", out)


SHELL = [(math.sin(math.radians(70)) * math.sin(math.radians(a)), math.cos(math.radians(70)), math.sin(math.radians(70)) * math.cos(math.radians(a)))
         for a in (90, 210, 330)]                         # three places round the oxygen atom, at 110 degrees to the C-O bond


def cluster(c, bodies, at, scale, turn=0.0, tilt=0.0, bonds=(), colour=IN):
    """Molecules in one picture, mixed in depth. bodies are (molecule, places); bonds are pairs of points in space, drawn dashed."""
    parts = []
    for mol, xyz in bodies:
        parts += models.pieces(c, mol, turn, tilt, scale, at, True, xyz)
    for p, q in bonds:
        a, za, _ = models._place(np.asarray(p, float), turn, tilt, at, scale)
        b, zb, _ = models._place(np.asarray(q, float), turn, tilt, at, scale)
        parts.append(((za + zb) / 2, lambda a=a, b=b: c.segment(a, b, color=colour, width=1.0, dash="densely dashed")))
    c.fixed = 1.0
    models._paint(parts)

    def spot(p):
        return models._place(np.asarray(p, float), turn, tilt, at, scale)[0]

    return spot


def charge(c, x, y, plus=False, r=0.15, width=1.0):
    """The sign of a charge in a ring."""
    ink = POOR if plus else RICH
    c.circle((x, y), r, fill="white", color=ink, width=width)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=ink, width=width)
    if plus:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=ink, width=width)


def around(n, start=90.0):
    """n directions in the plane of the page."""
    return [(math.cos(math.radians(start + 360 * k / n)), math.sin(math.radians(start + 360 * k / n)), 0.0) for k in range(n)]


def corners(c, x0, x1, y0, y1, texts, colour="ink"):
    """The four corners of a cycle: texts is (upper left, upper right, lower left, lower right). Gives the ends for the four arrows:
    top, bottom, left (up) and right (down)."""
    for (x, y), t in zip(((x0, y1), (x1, y1), (x0, y0), (x1, y0)), texts, strict=True):
        words(c, x, y, t, colour)
    return ((x0 + 1.25, y1), (x1 - 1.25, y1)), ((x0 + 1.25, y0), (x1 - 1.25, y0)), ((x0, y0 + 0.35), (x0, y1 - 0.35)), ((x1, y1 - 0.35), (x1, y0 + 0.35))


def liquid(c, x0, x1, y0, y1, text="", colour=WATER):
    """A light field for a liquid, with its name in the lower right corner."""
    c.rounded_rect(x0, y0, x1, y1, 0.15, color=None, fill=tint(colour, 0.9), layer=UNDER)
    if text:
        words(c, x1 - 0.2, y0 + 0.3, text, colour, "left")


def hydrogen_chloride(c, top, low, side):
    """The cycle of hydrogen chloride for the problem of the missing side and for its answer; top, low and side are the words of the three ways."""
    page(c, 13.46 / 2.54, 2.5)
    liquid(c, 0.15, 13.3, 0.15, 1.85, "in water")
    words(c, 13.1, 5.85, "in the gas", GAS, "left")
    up, down, _, _ = corners(c, 2.2, 8.9, 1.3, 4.9, (r"$\mathrm{HCl}$", r"$\mathrm{H^+ + Cl^-}$", r"$\mathrm{HCl}$", r"$\mathrm{H^+ + Cl^-}$"))
    c.arrow(*up, color=GAS, width=1.4)
    c.arrow(*down, color=WATER, width=1.4)
    words(c, 5.5, 5.35, top, GAS)
    words(c, 5.5, 0.8, low, WATER)
    c.arrow((2.2, 1.65), (2.2, 4.5), color=OUT, width=1.4)
    c.arrow((8.9, 4.5), (8.9, 1.7), color=OUT, width=1.4)
    words(c, 5.5, 3.35, "both upright ways together", OUT)
    words(c, 5.5, 2.85, side, OUT)


__all__ = ["DMSO", "GAS", "GREY", "HALIDES", "IN", "MINUS", "OUT", "POOR", "PT", "RICH", "STRUT", "UNDER", "UNIT", "WATER", "WATERS", "SHELL", "around", "ball", "body",
           "bent", "charge", "cluster", "corners", "cross", "gas", "hook", "hydrogen_chloride", "ladder", "levels", "liquid", "math", "methoxide", "model", "mole", "molecules", "np", "num", "number_box", "page",
           "particles", "pka", "places", "put", "ruler", "show", "sulfoxide", "tint", "upright", "wall", "water_to_minus", "water_to_plus", "words"]
