"""Shared by the figures of O1 Chapter 1: molecules from their records, laid out again without a change of their bonds, the count
of the alkanes, and the energies of the bonds between equal atoms from heats of formation.
"""

from dataclasses import replace
from functools import cache
from itertools import combinations
from math import comb

import numpy as np
from _o1 import CENTRE, IN, OUT, RIGHT, STRUT, WRONG, cross, hook, page, tint

from chb.figlib import elements as el
from chb.figlib import models, molecules
from chb.figlib.tikz import Canvas

BOND, WHOLE = molecules.BOND, 0.80            # a bond of a skeleton, and one between two letters
TOUCH = {"H": 1.20, "C": 1.70, "N": 1.60, "O": 1.55, "Br": 1.85}      # half the distance at which two molecules touch, in angstroms
GREY, PALE = "#6B7280", "#D1D5DB"
FOUR = ("1-bromobutane", "2-bromobutane", "1-bromo-2-methylpropane", "2-bromo-2-methylpropane")      # the four brothers


def read(name):
    return molecules.structure(f"structures/{name}.yaml")


# ------------------------------------------------------------------------------------------ energies of bonds
KCAL = 4.184
HEAT = {k: v * KCAL for k, v in {"H": 52.095, "O": 59.553, "N": 112.979, "C": 171.291, "Si": 108.9, "H2O": -57.796, "H2O2": -32.58,
                                 "N2H4": 22.80, "NH3": -11.02, "SiH4": 8.2, "Si2H6": 19.2, "CH4": -17.88, "C2H6": -20.24}.items()}


def _apart(name, **atoms):
    return sum(HEAT[a] * k for a, k in atoms.items()) - HEAT[name]


SINGLE = {"C": _apart("C2H6", C=2, H=6) - 6 * _apart("CH4", C=1, H=4) / 4, "Si": _apart("Si2H6", Si=2, H=6) - 6 * _apart("SiH4", Si=1, H=4) / 4,
          "N": _apart("N2H4", N=2, H=4) - 4 * _apart("NH3", N=1, H=3) / 3, "O": _apart("H2O2", O=2, H=2) - 2 * _apart("H2O", O=1, H=2) / 2}
assert {k: round(v) for k, v in SINGLE.items()} == {"C": 331, "Si": 199, "N": 158, "O": 144}


# ------------------------------------------------------------------------------------------ the count of the alkanes
@cache
def branch(n):
    """Branches with n carbons: up to three smaller ones hang on the first carbon."""
    return 1 if n == 0 else three(n - 1, n - 1)


def three(total, most):
    """Ways to take three branches (none counts as one with 0 carbons) with this many carbons, the order does not count."""
    out = 0
    for a in range(min(total, most) + 1):
        for b in range(a + 1):
            d = total - a - b
            if 0 <= d <= b:
                x, y, z = branch(a), branch(b), branch(d)
                out += comb(x + 2, 3) if a == b == d else comb(x + 1, 2) * z if a == b else x * comb(y + 1, 2) if b == d else x * y * z
    return out


def alkanes(n):
    """Cayley's way: the trees with one middle carbon (all four branches smaller than half), and those with a middle bond."""
    half = (n - 1) // 2
    middle = 0
    for a in range(half + 1):
        for b in range(a + 1):
            for d in range(b + 1):
                e = n - 1 - a - b - d
                if 0 <= e <= d:
                    ways, sizes = 1, [a, b, d, e]
                    for s in set(sizes):
                        k = sizes.count(s)
                        ways *= comb(branch(s) + k - 1, k)
                    middle += ways
    pair = comb(branch(n // 2) + 1, 2) if n % 2 == 0 else 0
    return middle + pair


# ------------------------------------------------------------------------------------------ molecules on the page
def centred(c, p, draw):
    """Draw with the middle of the box at p. draw(canvas, at) gives a Drawn."""
    b = draw(Canvas(), (0.0, 0.0)).box
    return draw(c, (p[0] - (b[0] + b[2]) / 2, p[1] - (b[1] + b[3]) / 2))


def skeleton(c, mol, p, bond=BOND, **kw):
    """The skeletal formula with its middle at p."""
    return centred(c, p, lambda cc, at: molecules.skeletal(cc, mol, at, bond, **kw))


def whole(c, mol, p, bond=WHOLE, **kw):
    """Every atom with its letter and every bond, with the middle at p."""
    full = mol.with_hydrogens()
    return centred(c, p, lambda cc, at: molecules.skeletal(cc, full, at, bond, letters="all", **kw))


def dots(c, drawn, atoms, colour=CENTRE, r=0.095):
    """A dot on each of the atoms (numbers from 1) of a drawing."""
    for n in atoms:
        c.circle(drawn.atom(n), r, n=30, fill=colour if isinstance(colour, str) else colour[n], color="white", width=0.8)


def sticks(c, mol, p, scale=0.5, turn=0.0, tilt=0.0):
    """The model with balls and sticks, with its middle near p."""
    _, xyz = models.mo.solid(mol)
    q = models.view(np.asarray(xyz, float), turn, tilt)[:, :2]
    mid = (q.min(axis=0) + q.max(axis=0)) / 2
    models.molecule(c, mol, turn=turn, tilt=tilt, scale=scale, at=np.asarray(p, float) - scale * mid)


def spheres(c, mol, p, scale=0.3, turn=0.0, tilt=0.0):
    """The model with full balls: each atom as large as the room that it takes. Two balls at about the same height meet in
    a straight line, so each is cut there. Of the others the higher one covers the lower one."""
    full, xyz = models.mo.solid(mol)
    q = models.view(np.asarray(xyz, float), turn, tilt)
    mid = (q[:, :2].min(axis=0) + q[:, :2].max(axis=0)) / 2
    r = [TOUCH[a.symbol] for a in full.atoms]
    c.fixed = 1.0
    turns = np.linspace(0, 2 * np.pi, 91)[:-1]
    for i in np.argsort(q[:, 2]):
        edge = q[i, :2] + r[i] * np.column_stack([np.cos(turns), np.sin(turns)])
        for j in range(len(q)):
            d = q[j, :2] - q[i, :2]
            if j == i or abs(q[j, 2] - q[i, 2]) > 0.3 or np.hypot(*d) >= r[i] + r[j]:
                continue
            most = (d @ d + r[i] ** 2 - r[j] ** 2) / 2          # beyond this value of x.d the other ball is in front
            edge = cut(edge, q[i, :2], d, most)
        colour = el.colour(full.atoms[i].symbol)
        c.polygon([tuple(np.asarray(p, float) + scale * (e - mid)) for e in edge], fill=colour, color="#1E293B", width=0.6)


def cut(edge, origin, d, most):
    """The part of a polygon with (x - origin).d at most this value."""
    out = []
    for a, b in zip(edge, np.roll(edge, -1, axis=0), strict=True):
        u, v = (a - origin) @ d, (b - origin) @ d
        if u <= most:
            out.append(a)
        if (u <= most) != (v <= most):
            out.append(a + (b - a) * (most - u) / (v - u))
    return np.array(out)


def zigzag(p, n, bond=BOND, up=True):
    """The places of n atoms of a chain that starts at p, with 30 degrees between a bond and the horizontal."""
    return [(p[0] + k * bond * 0.8660254, p[1] + (k % 2) * (0.5 if up else -0.5) * bond) for k in range(n)]


def ray(p, deg, bond=BOND):
    """The place one bond away from p in a direction."""
    return (p[0] + bond * np.cos(np.radians(deg)), p[1] + bond * np.sin(np.radians(deg)))


def near(mol, n):
    return mol.neighbours(n)


def path(mol, a, b, before=0):
    """The atoms from a to b, along the only way that there is in a molecule without a ring."""
    if a == b:
        return [a]
    for m in near(mol, a):
        if m != before:
            rest = path(mol, m, b, a)
            if rest:
                return [a, *rest]
    return []


def longest(mol):
    """All chains of the greatest length, each once, from its end with the lower number of the record."""
    n = len(mol.atoms)
    ends = [i for i in range(1, n + 1) if len(near(mol, i)) <= 1]
    ways = [path(mol, a, b) for a, b in combinations(ends, 2)] or [[1]]
    most = max(map(len, ways))
    return [w for w in ways if len(w) == most]


def laid(mol, *degrees):
    """The same molecule in another drawing: the direction of the bond to atom 2, to atom 3 and so on, each from the atom before
    it in the record to which it is bound."""
    xy = [np.zeros(2)]
    assert len(degrees) == len(mol.atoms) - 1, (len(degrees), len(mol.atoms))
    for n, deg in enumerate(degrees, 2):
        root = min(near(mol, n))
        assert root < n
        xy.append(xy[root - 1] + [np.cos(np.radians(deg)), np.sin(np.radians(deg))])
    apart(xy)
    return replace(mol, xy=[tuple(map(float, p)) for p in xy])


def apart(xy):
    for p, q in combinations(xy, 2):
        assert np.hypot(*(p - q)) > 0.9, "two atoms of the drawing meet"


def along(mol, chain=None, up=False):
    """The drawing with the chain (or one of the longest) as a level zigzag from left to right. up: the second carbon stands
    higher than the first. The branches point away from the zigzag."""
    chain = chain or longest(mol)[0]
    xy = {}
    for k, a in enumerate(chain):
        xy[a] = np.array([k * 0.8660254, 0.5 * ((k % 2) == (1 if up else 0))])
    for k, a in enumerate(chain):
        high = 1 if (k % 2) == (1 if up else 0) else -1
        out = [m for m in near(mol, a) if m not in chain]
        for m, lean in zip(out, {0: (), 1: (0,), 2: (30, -30)}[len(out)], strict=True):
            grow(mol, xy, m, a, 90 * high + lean, high if len(out) == 1 else (1 if lean < 0 else -1))
    out = [xy[n] for n in range(1, len(mol.atoms) + 1)]
    apart(out)
    return replace(mol, xy=[tuple(map(float, p)) for p in out])


def grow(mol, xy, n, root, deg, side):
    """Put a branch on the drawing, each next bond 60 degrees to the side."""
    xy[n] = xy[root] + [np.cos(np.radians(deg)), np.sin(np.radians(deg))]
    more = [m for m in near(mol, n) if m != root]
    for m, turn in zip(more, {0: (), 1: (-60,), 2: (-60, 60), 3: (-90, 0, 90)}[len(more)], strict=True):
        grow(mol, xy, m, n, deg + turn * side, -side if len(more) == 1 else side)

# ------------------------------------------------------------------------------------------ is it the same skeleton?
def shape(n, pairs):
    """One word for a tree of n atoms (numbers from 0), the same for every way to number them: from its middle, each branch is
    written before the ones that come later in the alphabet."""
    near_ = {i: [] for i in range(n)}
    for a, b in pairs:
        near_[a].append(b)
        near_[b].append(a)

    def word(i, root):
        return "(" + "".join(sorted(word(j, i) for j in near_[i] if j != root)) + ")"

    left, rest = {i: len(v) for i, v in near_.items()}, set(near_)
    while len(rest) > 2:                              # take the ends away until one or two atoms are left: the middle
        ends = [i for i in rest if left[i] <= 1]
        rest -= set(ends)
        for i in ends:
            for j in near_[i]:
                left[j] -= 1
    return min(word(i, None) for i in rest) if len(rest) == 1 else min(word(a, b) + word(b, a) for a in rest for b in rest if a != b)


def one_more(mol):
    """What comes out when one carbon goes on each carbon that has a hydrogen: {shape: how many places give it}."""
    n, pairs, out = len(mol.atoms), [(b.a, b.b) for b in mol.bonds], {}
    for i, a in enumerate(mol.atoms):
        if a.h:
            w = shape(n + 1, [*pairs, (i, n)])
            out[w] = out.get(w, 0) + 1
    return out


def shape_of(mol):
    return shape(len(mol.atoms), [(b.a, b.b) for b in mol.bonds])


HEXANES = ("hexane", "2-methylpentane", "3-methylpentane", "2-3-dimethylbutane", "2-2-dimethylbutane")
HEPTANES = ("heptane", "2-methylhexane", "3-methylhexane", "3-ethylpentane", "2-4-dimethylpentane", "2-3-dimethylpentane", "2-2-dimethylpentane",
            "3-3-dimethylpentane", "2-2-3-trimethylbutane")


__all__ = ["BOND", "CENTRE", "FOUR", "GREY", "HEAT", "HEPTANES", "HEXANES", "IN", "OUT", "PALE", "RIGHT", "SINGLE", "STRUT", "WHOLE", "WRONG",
           "alkanes", "along", "apart", "branch", "centred", "cross", "cut", "dots", "grow", "hook", "laid", "longest", "near",
           "one_more", "page", "path", "ray", "read", "shape", "shape_of", "skeleton", "spheres", "sticks", "three", "tint", "whole", "zigzag"]


# ------------------------------------------------------------------------------------------ models of clay
def open_view(xyz):
    """The view in which no ball hides behind another one: the smallest distance on the page is as large as it can be."""
    def least(way):
        q = models.view(xyz, *way)[:, :2]
        return min(np.hypot(*(a - b)) for a, b in combinations(q, 2))

    return max(((turn, tilt) for turn in range(0, 180, 10) for tilt in range(0, 91, 10)), key=least)


def clay(c, mol, p, s, balls):
    """A model of clay and toothpicks without its hydrogens. balls is {symbol: colour of the clay}. Gives the places of the balls."""
    xyz = np.asarray(models.mo.solid(mol)[1], float)[: len(mol.atoms)]
    q = models.view(xyz, *open_view(xyz))
    mid = (q[:, :2].min(axis=0) + q[:, :2].max(axis=0)) / 2
    at, r = np.asarray(p) + s * (q[:, :2] - mid), 0.42 * s
    for b in mol.bonds:
        c.segment(at[b.a], at[b.b], color="#A16207", width=2.4)
    for i in np.argsort(q[:, 2]):
        c.circle(at[i], r, n=40, fill=balls[mol.atoms[i].symbol], color="#1E293B", width=0.7)
        c.circle((at[i][0] - 0.3 * r, at[i][1] + 0.35 * r), 0.16 * r, n=16, fill="#FFFFFF", color=None)
    return at


def holder(mol, symbol="Br"):
    """The number of the carbon that holds this atom, and how many other carbons touch it."""
    n = next(i for i, a in enumerate(mol.atoms, 1) if a.symbol == symbol)
    k = near(mol, n)[0]
    return k, sum(mol.atoms[m - 1].symbol == "C" for m in near(mol, k))


def written(smiles, chain=None, up=False):
    """A molecule without a record of its own, drawn as a level zigzag."""
    return along(molecules.mole.read(smiles), chain, up)
