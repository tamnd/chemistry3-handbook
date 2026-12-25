"""Shared by the figures of M1, Chapter 12: rings from their records, pieces of chains with double bonds, models of rings in space,
and the numbers of the rings from the reviews and from the data set rings-and-ceilings."""

import csv
import math

import numpy as np
from _m1 import box, link, row, says
from _m1_04 import dots, piece
from _m1_08 import (
    CAP, FULL, GREY, HOT, MARK, ONE, RIGHT, THREE, TWO, WRONG, W, bead, brackets, chain, cross, dot, drops, figure, graph, hook, lines, molecules, page,
    panel, shape, spots, tint, walk, words,
)

from chb import molecule as mole
from chb.figlib import models
from chb.figlib.tikz import FILL
from chb.mechanism import Arrow

R = 8.314462618
KCAL = 4.184
STRAIN = {3: 54.5, 4: 30.6, 5: 6.8, 6: 2.5, 8: 7.4}       # kcal/mol, rings with one double bond
STRAIN = {n: KCAL * e for n, e in STRAIN.items()}
CYCLENE = {3: "cyclopropene", 4: "cyclobutene", 5: "cyclopentene", 6: "cyclohexene", 8: "cyclooctene-cis"}


def data():
    """{name: (heat in kJ/mol, entropy in J/(mol K) or None, ceiling in degrees Celsius or None)}, each heat and entropy given off."""
    with open("data/M1/rings-and-ceilings/extract/lactones.csv", newline="", encoding="utf-8") as f:
        return {r["lactone"]: tuple(float(r[k]) if r[k] else None for k in ("heat", "entropy", "ceiling")) for r in csv.DictReader(f)}


def stays(celsius, heat, entropy):
    """The ring in balance with living chains in mol/L. heat in kJ/mol and entropy in J/(mol K) are given off and lost."""
    return math.exp((-1000 * heat / (celsius + 273.15) + entropy) / R)


def draw(c, smiles, xy, x, y, bond=0.6, pairs=(), **kw):
    """A molecule from a SMILES with atom maps and a place for each map, in bonds. (x, y) is the place of the map 1.
    pairs are the maps of the atoms that show
    their lone pairs. Gives the drawing and the function that turns a map into a place."""
    mol = mole.read(smiles)
    mol.xy = [xy[a.map] for a in mol.atoms]
    index = {a.map: i for i, a in enumerate(mol.atoms)}
    first = np.subtract(mol.xy[0], xy[1])
    d = molecules.skeletal(c, mol, at=tuple(np.array([x, y], float) + bond * first), bond=bond, pairs=[index[k] + 1 for k in pairs], **kw)
    return d, lambda k: d.at[index[k]]


def flat(angles, start=(0.0, 0.0)):
    """The places 1, 2, 3 ... of a chain whose bonds have these directions in degrees."""
    out = {1: tuple(start)}
    for k, a in enumerate(angles):
        x, y = out[k + 1]
        out[k + 2] = (x + math.cos(math.radians(a)), y + math.sin(math.radians(a)))
    return out


def solid(name, turn=0.0):
    """The record of a ring and its places, with the mean plane of the ring atoms lying across the page and the longest direction
    from left to right. turn is in degrees in the page."""
    mol = molecules.structure(f"structures/{name}.yaml")
    full, xyz = mole.solid(mol)
    xyz = np.array(xyz, float)
    heavy = [i for i, a in enumerate(full.atoms) if a.symbol != "H"]
    p = xyz - xyz[heavy].mean(axis=0)
    _, _, axes = np.linalg.svd(p[heavy])
    axes[2] = np.cross(axes[0], axes[1])
    a = math.radians(turn)
    spin = np.array([[math.cos(a), -math.sin(a), 0], [math.sin(a), math.cos(a), 0], [0, 0, 1]])
    return mol, full, p @ axes.T @ spin.T


def boat():
    """L-Lactide seen from the side: the two CH groups are the ends of the boat, at the left and at the right, and up is up."""
    mol = molecules.structure("structures/l-lactide.yaml")
    _, xyz = mole.solid(mol)
    xyz = np.array(xyz, float)
    u = xyz[5, :2] - xyz[1, :2]
    u = u / np.linalg.norm(u)
    return mol, np.stack([xyz[:, 0] * u[0] + xyz[:, 1] * u[1], xyz[:, 2], xyz[:, 0] * u[1] - xyz[:, 1] * u[0]], axis=1)


def line_of(points):
    """The slope and the height at 0 of the best line through the points."""
    mx, my = (sum(p[k] for p in points) / len(points) for k in (0, 1))
    slope = sum((x - mx) * (y - my) for x, y in points) / sum((x - mx) ** 2 for x, _ in points)
    return slope, my - slope * mx


# exr:rop-line-of-a-ring: the ring that is left in mol/L at five temperatures, invented
INVENTED = [(1000 / (t + 273.15), math.log(m)) for t, m in ((40, 0.16), (60, 0.27), (80, 0.42), (100, 0.62), (120, 0.89))]


def ring_angle(full, xyz):
    """The mean angle of the ring at the carbon atoms of its C=C bond, in degrees."""
    b = next(b for b in full.bonds if b.order == 2 and {full.atoms[b.a].symbol, full.atoms[b.b].symbol} == {"C"})
    out = []
    for i, j in ((b.a, b.b), (b.b, b.a)):
        k = next(q for z in full.bonds if i in (z.a, z.b) for q in (z.a, z.b) if q not in (i, j) and full.atoms[q].symbol == "C")
        u, v = xyz[j] - xyz[i], xyz[k] - xyz[i]
        out.append(math.degrees(math.acos(u @ v / np.linalg.norm(u) / np.linalg.norm(v))))
    return sum(out) / 2


# The ring of lactide in bonds of the ring: 1 is the attacked carbon atom, 2 the oxygen atom that lets go, 7 the oxygen atom of the C=O group
LACTIDE = "[C:1]1(=[O:7])[O:2][CH:3]([CH3:9])[C:4](=[O:10])[O:5][CH:6]1[CH3:11]"
_h = math.sqrt(3) / 2
HEXAGON = {1: (-_h, 0.5), 2: (-_h, -0.5), 3: (0, -1), 4: (_h, -0.5), 5: (_h, 0.5), 6: (0, 1), 7: (-2 * _h, 1), 9: (0, -2), 10: (2 * _h, -1), 11: (0, 2)}


def tag(c, p, text, colour="ink", r=0.2):
    """A letter in the place of an atom that has no symbol, as M or R."""
    c.circle(p, r, fill="white", color=None, layer=MARK)
    words(c, p[0], p[1], text, colour)


def patch(c, p, colour, r=0.24):
    """A light patch behind an atom."""
    c.circle(p, r, fill=tint(colour, 0.65), color=None, layer=FILL)


def push(c, drawing, *arrows):
    """Curved arrows for pairs of electrons. An arrow is (start, end), and each of them is a map or a pair of maps."""
    index = {a.map: i for i, a in enumerate(drawing.mol.atoms)}
    others = []
    for p, q in arrows:
        molecules.push(c, drawing, Arrow(p, q), index, others=others)


def ringlet(c, p, r=0.17, colour=ONE, gap=None):
    """A closed ring as a small hoop, or an open one with a gap at the angle `gap`."""
    if gap is None:
        c.circle(p, r, color=colour, width=1.8)
    else:
        c.arc(p, r, gap + 40, gap + 320, color=colour, width=1.8)


__all__ = ["CAP", "CYCLENE", "FILL", "FULL", "GREY", "HEXAGON", "HOT", "INVENTED", "KCAL", "LACTIDE", "MARK", "ONE", "R", "RIGHT", "STRAIN", "THREE", "TWO", "W",
           "WRONG", "bead", "boat", "box", "brackets", "chain", "cross", "data", "dot", "dots", "draw", "drops", "figure", "flat", "graph",
           "hook", "line_of", "lines", "link", "math", "models", "mole", "molecules", "np", "page", "panel", "patch", "piece", "push", "ring_angle",
           "ringlet", "row", "says", "shape", "solid", "spots", "stays", "tag", "tint", "walk", "words"]
