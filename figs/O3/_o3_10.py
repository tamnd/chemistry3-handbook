"""Shared by the figures of O3, Chapter 10 "Nucleophiles on One Scale": the numbers of data/O3/mayr-numbers, constants and times,
plots of lg k against E, vessels, and small ions with their solvent molecules in space.

    n, s = partner("styrene", "dichloromethane")            # 0.78, 0.95
    lgk("styrene", -5.53)                                   # -4.51, by a short name of PARTNERS
    clock(6.3 * 3600)                                       # "6.3 h"
    f = plot(c, (1.2, 1.0, 9.0, 7.5), (-6, 6), (-6, 12))    # E to the right, lg k upwards

A ball has the colour of its element, as in all volumes.
"""

import csv
import math
import os

import numpy as np
from _o3 import CENTRE, GREY, IN, MODELS, OUT, POINT, POOR, RICH, STRUT, bent, computed, cross, hook, measured, model, page, put, tint
from _o3_numbers import MAYR_E, MAYR_N, fit, half_life

from chb import molecule as mole
from chb.figlib import BACK as UNDER
from chb.figlib import levels, models, molecules
from chb.figlib import physics as pl

HERE = os.path.dirname(os.path.abspath(__file__))
PURPLE = MODELS["C"]
YEAR = 3.156e7                                            # s
CEILING = 7.4e9                                           # L/(mol s), the limit of diffusion in water: P4, ex:cro-limit-in-water


def rows(name):
    with open(os.path.join(HERE, "..", "..", "data", "O3", "mayr-numbers", "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


_N = {(r["partner"], r["in"]): (float(r["N"]), float(r["sN"])) for r in rows("nucleophiles")}
_E = {r["cation"]: float(r["E"]) for r in rows("cations")}


def partner(name, place="water"):
    """(N, slope) of the database."""
    return _N[name, place]


# The partners of the chapter: short name -> (N, slope), ink, dash
PARTNERS = {
    "styrene": (partner("styrene", "dichloromethane"), OUT, "solid"),
    "(Z)-but-2-ene": (partner("(Z)-but-2-ene", "dichloromethane"), GREY, "solid"),
    "methylenecyclopentane": (partner("methylenecyclopentane", "dichloromethane"), CENTRE, "dashed"),
    "80 % ethanol": (partner("80 % ethanol", "itself"), GREY, "dash dot"),
    "chloride": (partner("chloride", "80 % ethanol"), PURPLE, "dashed"),
    "propan-1-amine": (partner("propan-1-amine"), IN, "solid"),
    "water": (partner("water"), GREY, "dashed")}
NAMES = {"(Z)-but-2-ene": r"(\textit{Z})-but-2-ene", "80 % ethanol": r"80\,\% ethanol", "chloride": r"chloride in 80\,\% ethanol"}
CATIONS = list(MAYR_E.values())                           # 5.47, 3.63, 0, -1.36, -4.72, -5.53

for _n, (_a, _b, _) in MAYR_N.items():
    assert PARTNERS[_n][0] == (_a, _b), _n
assert set(CATIONS) <= set(_E.values())


def at(pair, e):
    """lg k of the pair (N, slope) with the cation e."""
    return pair[1] * (pair[0] + e)


def lgk(name, e):
    return at(PARTNERS[name][0], e)


def time(lg, amount=1.0):
    """The half-life in seconds, from lg k and the amount of the partner in mol/L."""
    return half_life(10 ** lg * amount)


def points(name):
    return [(float(r["x"]), float(r["y"])) for r in rows("points") if r["set"] == name]


def two_digits(v):
    v = float(f"{v:.2g}")
    return f"{v:.0f}" if v >= 9.95 else f"{v:.1f}" if v >= 0.995 else f"{v:.2f}"


def clock(t):
    """A time with two digits and a unit that suits it."""
    for end, unit, one in ((1e-9, "ps", 1e-12), (1e-6, "ns", 1e-9), (1e-3, r"\textmu s", 1e-6), (0.1, "ms", 1e-3), (60, "s", 1), (3600, "min", 60),
                           (2 * 86400, "h", 3600), (3 * YEAR, "days", 86400)):
        if t < end:
            return two_digits(t / one) + " " + unit
    return two_digits(t / YEAR) + " years"


def num(v, digits=2):
    """A number with a real minus sign, in math."""
    return f"${v:.{digits}f}$"


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def lines(c, x, y, texts, colour="ink", pos="center", step=0.44):
    """Rows of words with the first one at y."""
    for k, t in enumerate([texts] if isinstance(texts, str) else texts):
        words(c, x, y - step * k, t, colour, pos)


def box(c, x0, y0, x1, y1, colour=GREY, k=None, width=0.8, r=0.12):
    c.rounded_rect(x0, y0, x1, y1, r, color=colour, width=width, fill=None if k is None else tint(colour, k))


def number_box(c, x, y, w, h, texts, colour=GREY, k=0.92, line=0.44, strong=False):
    texts = [texts] if isinstance(texts, str) else texts
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.12, color=colour, width=1.3 if strong else 0.8, fill=tint(colour, k))
    lines(c, x, y + line * (len(texts) - 1) / 2, texts, step=line)


# ------------------------------------------------------------------------------- plots
def plot(c, where, xr, yr, xticks=None, yticks=None, x=r"$E$ of the cation", y=r"$\lg k$", grid=True, xlabels=None, ylabels=None):
    """A frame with its words: x under the axis at the right, y over the axis at the left."""
    f = pl.Frame(c, xr, yr, box=where)
    f.axes("", "", xticks=xticks, yticks=yticks, xticklabels=xlabels, yticklabels=ylabels, grid=grid)
    if x:
        words(c, (where[0] + where[2]) / 2, where[1] - 0.85, x)
    if y:
        words(c, where[0] - 0.55, where[3] + 0.55, y, pos="right")
    return f


def spot(f, x, y):
    return f.pts([x], [y])[0]


def dots(c, f, pts, ink=POINT, r=0.085):
    for x, y in pts:
        c.circle(spot(f, x, y), r, fill=ink, color=ink, width=0.6)


def ruler(c, x0, x1, y, low, high, ticks, name="", colour="ink", labels=None, up=False):
    """A level ruler with its numbers under it (or over it). Gives the function from a number to its place."""
    s = 1 if up else -1
    place = lambda v: x0 + (x1 - x0) * (v - low) / (high - low)
    c.segment((x0, y), (x1, y), color=colour, width=0.9)
    for k, v in enumerate(ticks):
        c.segment((place(v), y), (place(v), y + 0.12 * s), color=colour, width=0.8)
        words(c, place(v), y + 0.38 * s, labels[k] if labels else f"${v:g}$", "mutedtext")
    if name:
        words(c, (x0 + x1) / 2, y + 0.85 * s, name)
    return place


# ------------------------------------------------------------------------------- vessels
def flask(c, x, y, h, colour=IN, k=0.8, level=0.5, label=()):
    """A conical flask with its foot at y and its middle at x. Gives the functions left(z) and the top of the liquid."""
    w, neck, slope = 0.46 * h, 0.13 * h, 0.68 * h
    half = lambda z: w + (neck - w) * min(z / slope, 1.0)
    z = level * h
    if level:
        c.polygon([(x - w, y), (x + w, y), (x + half(z), y + z), (x - half(z), y + z)], fill=tint(colour, k), color=None, layer=UNDER)
        c.segment((x - half(z), y + z), (x + half(z), y + z), color=colour, width=0.8)
    c.path([(x - neck, y + h), (x - neck, y + slope), (x - w, y), (x + w, y), (x + neck, y + slope), (x + neck, y + h)], color="ink", width=1.1)
    c.segment((x - 1.25 * neck, y + h), (x + 1.25 * neck, y + h), color="ink", width=1.1)
    lines(c, x, y - 0.4, label)
    return half, y + z


def vial(c, x, y, h, colour, k, w=0.42):
    c.polygon([(x - w, y), (x + w, y), (x + w, y + 0.72 * h), (x - w, y + 0.72 * h)], fill=tint(colour, k) if k < 1 else "white", color=None, layer=UNDER)
    c.path([(x - w, y + h), (x - w, y), (x + w, y), (x + w, y + h)], color="ink", width=1.0)
    c.segment((x - w, y + 0.72 * h), (x + w, y + 0.72 * h), color=GREY, width=0.7)


def ion(c, x, y, text, ink, r=0.27):
    c.circle((x, y), r, fill=tint(ink, 0.82), color=ink, width=0.9)
    words(c, x, y, text)


def charge(c, x, y, plus=False, r=0.15, width=1.0):
    """The sign of a charge in a ring."""
    ink = POOR if plus else RICH
    c.circle((x, y), r, fill="white", color=ink, width=width)
    c.segment((x - 0.55 * r, y), (x + 0.55 * r, y), color=ink, width=width)
    if plus:
        c.segment((x, y - 0.55 * r), (x, y + 0.55 * r), color=ink, width=width)


# ------------------------------------------------------------------------------- molecules in space
OH, HOH = 0.958, math.radians(104.5)


def _unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def _square(u, spin):
    a = _unit(np.cross(u, (0, 0, 1) if abs(u[2]) < 0.9 else (0, 1, 0)))
    s = math.radians(spin)
    return math.cos(s) * a + math.sin(s) * np.cross(u, a)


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


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def places(mol):
    """The places of all atoms of a record, the hydrogen atoms last, in angstroms."""
    return np.array(mole.solid(mol)[1], float)


def water_to_minus(target, u, d=2.2, spin=0.0):
    """A water molecule that gives one hydrogen atom to the place `target`: H at the distance d along u. (molecule, places)"""
    target, u = np.asarray(target, float), _unit(u)
    h = target + d * u
    o = h + OH * u
    return body("O", [o, h, o + OH * (-math.cos(HOH) * u + math.sin(HOH) * _square(u, spin))])


def ethanol_to_minus(target, u, d=2.2, spin=0.0):
    """The same with a molecule of ethanol."""
    mol = record("ethanol")
    p = places(mol)
    o = next(i for i, a in enumerate(mol.atoms) if a.symbol == "O")
    h = min((i for i in range(len(p)) if i != o and np.linalg.norm(p[i] - p[o]) < 1.1), key=lambda i: np.linalg.norm(p[i] - p[o]))
    p = p - p[h]
    p = _spun(_turned(p, p[o], _unit(u)), u, spin)
    return mol, p + np.asarray(target, float) + d * _unit(u)


def ball(symbol, p=(0, 0, 0)):
    return body(f"[{symbol}]", [p])


def cluster(c, bodies, where, scale, turn=0.0, tilt=0.0, bonds=(), colour=IN):
    """Molecules in one picture, mixed in depth. bodies are (molecule, places); bonds are pairs of points in space, drawn dashed."""
    parts = []
    for mol, xyz in bodies:
        parts += models.pieces(c, mol, turn, tilt, scale, where, True, xyz)
    for p, q in bonds:
        a, za, _ = models._place(np.asarray(p, float), turn, tilt, where, scale)
        b, zb, _ = models._place(np.asarray(q, float), turn, tilt, where, scale)
        parts.append(((za + zb) / 2, lambda a=a, b=b: c.segment(a, b, color=colour, width=1.0, dash="densely dashed")))
    c.fixed = 1.0
    models._paint(parts)
    return lambda p: models._place(np.asarray(p, float), turn, tilt, where, scale)[0]


def around(n, start=90.0):
    """n directions in the plane of the page."""
    return [(math.cos(math.radians(start + 360 * k / n)), math.sin(math.radians(start + 360 * k / n)), 0.0) for k in range(n)]


__all__ = ["CATIONS", "CEILING", "CENTRE", "GREY", "IN", "NAMES", "OUT", "PARTNERS", "POINT", "POOR", "PURPLE", "RICH", "UNDER", "YEAR", "around", "at", "ball", "bent", "body", "box", "charge",
           "clock", "cluster", "computed", "cross", "dots", "ethanol_to_minus", "fit", "flask", "half_life", "hook", "ion", "levels", "lgk", "lines", "math", "measured", "model",
           "models", "molecules", "np", "num", "number_box", "page", "partner", "places", "plot", "points", "put", "record", "rows", "ruler", "spot", "time", "tint", "two_digits",
           "vial", "water_to_minus", "words"]
