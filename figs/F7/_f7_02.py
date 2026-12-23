"""Shared by the figures of F7, Chapter 2: the forty molecules with the main axis upright, molecules composed from usual lengths, the elements
of a molecule as parts of its picture, the view along the main axis, and the path of the six questions."""

import itertools
import math

import numpy as np
from _f7 import DASH, IMPROPER, INVERSION, MIRROR, TURN, _spot, axis, group, mark, plane

from chb.figlib import elements, models, molecules
from chb.molecule import Atom, Bond, Molecule, solid

X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)

# the box of each of the forty molecules of P1, Chapter 11, from the count of the moves of the records by a program: box, moves, molecules
BOXES = [
    ("Doh", None, [("beryllium-chloride", "BeCl2"), ("carbon-dioxide", "CO2"), ("carbon-disulfide", "CS2"), ("ethyne", "C2H2"), ("xenon-difluoride", "XeF2")]),
    ("Cov", None, [("carbonyl-sulfide", "COS"), ("dinitrogen-monoxide", "N2O"), ("hydrogen-cyanide", "HCN")]),
    ("Oh", 48, [("sulfur-hexafluoride", "SF6")]),
    ("Td", 24, [("methane", "CH4"), ("silane", "SiH4"), ("tetrachloromethane", "CCl4")]),
    ("D6h", 24, [("benzene", "C6H6")]),
    ("D4h", 16, [("xenon-tetrafluoride", "XeF4")]),
    ("D3h", 12, [("boron-trifluoride", "BF3"), ("sulfur-trioxide", "SO3"), ("phosphorus-pentafluoride", "PF5")]),
    ("D3d", 12, [("ethane", "C2H6")]),
    ("D2h", 8, [("ethene", "C2H4")]),
    ("C4v", 8, [("bromine-pentafluoride", "BrF5")]),
    ("C3v", 6, [("chloromethane", "CH3Cl"), ("trichloromethane", "CHCl3"), ("ammonia", "NH3"), ("phosphane", "PH3"), ("arsane", "AsH3"),
                ("nitrogen-trifluoride", "NF3"), ("phosphorus-trifluoride", "PF3")]),
    ("C2v", 4, [("water", "H2O"), ("hydrogen-sulfide", "H2S"), ("hydrogen-selenide", "H2Se"), ("sulfur-dioxide", "SO2"), ("ozone", "O3"), ("nitrogen-dioxide", "NO2"),
                ("formaldehyde", "H2CO"), ("dichloromethane", "CH2Cl2"), ("sulfur-tetrafluoride", "SF4"), ("chlorine-trifluoride", "ClF3")]),
    ("C2", 2, [("hydrogen-peroxide", "H2O2")]),
    ("Cs", 2, [("methanol", "CH3OH"), ("ethanol", "C2H5OH")]),
]


def ce(formula):
    """A formula in TeX with its numbers below: SF6."""
    return r"\mathrm{" + "".join(f"_{{{ch}}}" if ch.isdigit() else ch for ch in formula) + "}"


def box_name(name):
    """The name of a box in TeX, with o for a line without end: Doh."""
    return group(name[0] + name[1:].replace("o", r"\infty ", 1)) if name in ("Doh", "Cov") else group(name)


def upright(xyz, way):
    """The places after the shortest turn that brings the direction way to the upright axis y."""
    a, b = np.asarray(way, float) / np.linalg.norm(way), np.array([0.0, 1.0, 0.0])
    v, k = np.cross(a, b), float(a @ b)
    if k < -0.999999:
        return np.asarray(xyz, float) * [1, -1, -1]
    s = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
    return np.asarray(xyz, float) @ (np.eye(3) + s + s @ s / (1 + k)).T


def read(name, way=Y):
    """A molecule of the handbook and its places, with the middle of its atoms at the zero and the direction way of the record upright."""
    mol = molecules.structure(f"structures/{name}.yaml")
    xyz = np.asarray(solid(mol)[1], float)
    return mol, upright(xyz - xyz.mean(axis=0), way)


def made(symbols, xyz, bonds):
    """A molecule from its atoms, places and bonds, for the ones that have no record."""
    return Molecule("", [Atom(s) for s in symbols], [Bond(*b) for b in bonds], record={"space": {"xyz": [list(map(float, p)) for p in xyz]}}), np.asarray(xyz, float)


def ring(n, r, y=0.0, start=0.0):
    """n places on a circle around the upright axis, the first one at the angle start from x toward z."""
    return [(r * math.cos(math.radians(start + 360 * k / n)), y, r * math.sin(math.radians(start + 360 * k / n))) for k in range(n)]


def ethane(twist):
    """Ethane with the C-C bond upright and the lower end turned by twist degrees against the upper one."""
    top = ring(3, 1.019, 1.157)
    return made("CC" + 6 * "H", [(0, 0.768, 0), (0, -0.768, 0), *top, *ring(3, 1.019, -1.157, twist)], [(0, 1), *((0, k) for k in (2, 3, 4)), *((1, k) for k in (5, 6, 7))])


def allene():
    return read("propa-1-2-diene", Z)


def only_centre():
    """A chain CHFCl-CHFCl whose equal atoms are opposite: only the inversion is left. Lengths as in smaller molecules."""
    a = math.radians(70.5)
    far = [("H", 1.09), ("F", 1.36), ("Cl", 1.76)]
    top = [(d * math.sin(a) * math.cos(math.radians(120 * k)), 0.77 + d * math.cos(a), d * math.sin(a) * math.sin(math.radians(120 * k))) for k, (_, d) in enumerate(far)]
    return made(["C", "C", *[s for s, _ in far] * 2], [(0, 0.77, 0), (0, -0.77, 0), *top, *(tuple(-t for t in p) for p in top)],
                [(0, 1), (0, 2), (0, 3), (0, 4), (1, 5), (1, 6), (1, 7)])


def sf5cl():
    d = 1.56
    return made(["S", "F", "F", "F", "F", "F", "Cl"], [(0, 0, 0), (d, 0, 0), (0, 0, d), (-d, 0, 0), (0, 0, -d), (0, -d, 0), (0, 2.05, 0)], [(0, k) for k in range(1, 7)])


def boric_acid():
    """B(OH)3, flat, with the three O-H bonds bent the same way round."""
    o = ring(3, 1.36)
    h = [(p[0] + 0.97 * math.cos(math.radians(120 * k + 67)), 0, p[2] + 0.97 * math.sin(math.radians(120 * k + 67))) for k, p in enumerate(o)]
    return made("BOOOHHH", [(0, 0, 0), *o, *h], [(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6)])


def sixty():
    """The cage of C60 from its shape, with 1.45 angstroms on the edges of the five-sided faces and 1.40 between two six-sided ones, and one
    axis of order five upright. Gives the molecule, its places and the six axes of order five."""
    t = (1 + math.sqrt(5)) / 2
    corners = [np.array(p, float) for s in (1, -1) for u in (1, -1) for p in ((0, s, u * t), (s, u * t, 0), (u * t, 0, s))]
    edge = 2 * 1.45 + 1.40
    corners = [p * edge / 2 for p in corners]
    atoms = [(p + (q - p) * 1.45 / edge) for p, q in itertools.permutations(corners, 2) if abs(np.linalg.norm(p - q) - edge) < 1e-6]
    xyz = upright(np.array(atoms), corners[0])
    assert len(xyz) == 60
    bonds = [(i, j) for i, j in itertools.combinations(range(60), 2) if np.linalg.norm(xyz[i] - xyz[j]) < 1.5]
    assert len(bonds) == 90
    ways = upright(np.array([p / np.linalg.norm(p) for p in corners]), corners[0])
    return made("C" * 60, xyz, bonds)[0], xyz, [w for w in ways if w[1] > 0]


def elems(c, v, parts):
    """The elements of a molecule for `more`: ("a", way, n, half), ("s", way, n, half) for an improper axis, ("p", normal, half), ("i", half)."""
    out = []
    for kind, *rest in parts:
        if kind in "as":
            way, n, half = rest
            out += axis(c, way, n, *v, half=half, improper=kind == "s")
        elif kind == "p":
            normal, half = rest
            out += plane(c, normal, *v, half=half, up=Y if abs(normal[1]) < 0.9 else X)
        else:
            (a, z), (b, _) = _spot([rest[0] * t for t in rest[1]], *v), _spot([-rest[0] * t for t in rest[1]], *v)
            o = _spot((0, 0, 0), *v)[0]
            out += [(z - 9, lambda a=a, b=b: c.segment(a, b, color=INVERSION, width=1.4, dash=DASH[INVERSION])), (9, lambda o=o: mark(c, o, 1, 0.22))]
    return out


def show(c, model, v, parts=()):
    """A molecule with its elements. model is the pair of read or made, v is (turn, tilt, scale, at)."""
    mol, xyz = model
    models.molecule(c, mol, v[0], v[1], scale=v[2], at=v[3], xyz=xyz, more=elems(c, v, parts))


def along(c, at, r, front, back, lines=(), planes=(), n=2, hub="C", symbol="H", ends=1.55):
    """The view along the main axis: filled dots at the angles front, open rings at the angles back, axes across at the angles lines and
    mirrors at the angles planes. Angles run counter-clockwise from the right."""
    def spot(d, a):
        return at[0] + d * math.cos(math.radians(a)), at[1] + d * math.sin(math.radians(a))
    for a in planes:
        c.segment(spot(1.35 * r, a), spot(-1.35 * r, a), color=MIRROR, width=1.3, dash="dashed")
    for a in lines:
        c.segment(spot(ends * r, a), spot(-ends * r, a), color=TURN, width=1.2, dash="solid")
        mark(c, spot(ends * r + 0.14, a), n, 0.15)
    same = [a for a in back if any(abs((a - b + 180) % 360 - 180) < 1 for b in front)]
    for a in back:
        c.segment(at, spot(r, a), color="muted", width=1.0)
        c.circle(spot(r, a), 0.27 if a in same else 0.17, color="ink", fill="white", width=1.2)
    for a in front:
        c.segment(at, spot(r, a), color="ink", width=1.5)
        c.circle(spot(r, a), 0.15, color="ink", fill="#334155", width=1.0)
    elements.atom(c, at, hub, 0.24)


QUESTIONS = ("a line?", "a cube?", "which main axis?", "axes across?", "a mirror across?", "a mirror along?")


__all__ = ["BOXES", "IMPROPER", "INVERSION", "MIRROR", "QUESTIONS", "TURN", "X", "Y", "Z", "allene", "along", "boric_acid", "box_name", "ce", "elems", "ethane", "made",
           "only_centre", "read", "ring", "sf5cl", "show", "sixty", "upright"]
