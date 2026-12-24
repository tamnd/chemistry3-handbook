"""Shared by the figures of A2, Chapter 12: the letter of a centre from the record, a molecule laid out in space, skeletal formulas with
marks, a glove, a bottle, a dial for turned light, and curves of lines with a width.

The letters R and S are never written by hand. `letter` works them out from the SMILES of the record and `in_space` from the places of
the atoms. Both follow the first rules of Cahn, Ingold and Prelog and stop at a tie.
"""

import csv
import dataclasses
import math
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
from chb import molecule as mole
from chb.figlib import FULL, chem, figure, models, molecules, physics

from _a2 import CARBON, GREY, MAPS, OUT, PROTON, RIGHT, STRUT, WRONG, cross, hook, page, sign, strip, tint
from _a2_ideas import box, link
from _a2_spectra import Sheet

WIDE = 13.46
ONE, OTHER = "#0F6868", "#B45309"                  # one hand and the other hand; a word or a place repeats each colour
CENTRE = "#BE123C"                                  # the ring round a centre
LIGHT = "#1D4ED8"                                   # the swing of the light
STEP = 6.3                                          # Hz, the step of a CH3 group next to one hydrogen
DATA = Path(__file__).resolve().parents[2] / "data/A2/bmrb-hands/extract"
Z = {"H": 1, "C": 6, "N": 7, "O": 8, "F": 9, "P": 15, "S": 16, "Cl": 17, "Br": 35, "I": 53}
DEEP = 9                                            # spheres that are looked at


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def record(name):
    return molecules.structure(f"structures/{name}.yaml")


def words(c, x, y, text, colour="ink", pos="center", **kw):
    """Words with their middle at (x, y), on one line with their neighbours."""
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **{"gap": 0, **kw})


def it(letter, name=""):
    """(R)-name with the letter in italics."""
    return rf"(\emph{{{letter}}})" + (f"-{name}" if name else "")


def rows(name):
    """The rows of an extract of data/A2/bmrb-hands as dictionaries."""
    with open(DATA / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def carbon_lines():
    """The ten carbon lines of (R)-carvone, record 1202."""
    return [float(r["shift_ppm"]) for r in rows("carbon-lines.csv") if r["record"] == "bmse001202"]


# ------------------------------------------------------------------------------------------------ the ranking
@dataclass
class Node:
    """An atom in a branch. copy is True for the second writing of an atom at a double bond or at the end of a ring."""
    symbol: str
    index: int | None                   # None for a hydrogen that the record does not list
    copy: bool = False
    below: list = field(default_factory=list)

    @property
    def z(self):
        return Z[self.symbol]


def branch(mol, start, path, depth=DEEP):
    """The tree of atoms behind the bond from path[-1] to start."""
    a = mol.atoms[start]
    node = Node(a.symbol, start)
    if depth == 0:
        return node
    before = path[-1]
    node.below += [Node(mol.atoms[before].symbol, before, True) for _ in range(mol._bond(before, start).order - 1)]
    for j in mol._near(start):
        if j == before:
            continue
        if j in path:                   # the ring is closed: the atom is written once more and nothing follows it
            node.below.append(Node(mol.atoms[j].symbol, j, True))
            continue
        node.below += [Node(mol.atoms[j].symbol, j, True) for _ in range(mol._bond(start, j).order - 1)]
        node.below.append(branch(mol, j, [*path, start], depth - 1))
    node.below += [Node("H", None) for _ in range(a.h)]
    return node


def sets(node, d):
    """The atoms in sphere d behind the node, as sets of numbers: one set for each atom of the sphere before, the sets of
    the higher atoms first."""
    if d == 0:
        return ((node.z,),)
    if d == 1:
        return (tuple(sorted((x.z for x in node.below), reverse=True)),)
    return tuple(s for x in in_order(node.below, d - 1) for s in sets(x, d - 1))


def in_order(nodes, depth=DEEP):
    return sorted(nodes, key=lambda x: tuple(sets(x, d) for d in range(depth + 1)), reverse=True)


def decided(a, b):
    """The sphere in which two branches differ for the first time: 1 for the atoms on the centre. None for a tie."""
    return next((d + 1 for d in range(DEEP) if sets(a, d) != sets(b, d)), None)


def branches(mol, i, without=None):
    """The branches of the atom with the index i, the highest first. For the end of a double bond `without` is the other
    end."""
    out = [branch(mol, j, [i]) for j in mol._near(i) if j != without]
    return in_order(out + [Node("H", None) for _ in range(mol.atoms[i].h)])


def ranked(mol, n):
    """The four branches of the centre with the number n, the highest first. It stops when two of them are equal."""
    out = branches(mol, n - 1)
    if len(out) != 4 or any(decided(a, b) is None for a, b in zip(out, out[1:])):
        raise ValueError(f"{mol.smiles}: atom {n} has not four different neighbours")
    return out


def centres(mol):
    """The numbers of the carbon atoms with four different groups."""
    out = []
    for i, a in enumerate(mol.atoms):
        if a.symbol != "C" or len(mol._near(i)) + a.h != 4:
            continue
        four = branches(mol, i)
        if all(decided(x, y) for x, y in zip(four, four[1:])):
            out.append(i + 1)
    return out


def turns(places):
    """R or S from the directions of the four groups in space, given in the order of their ranks."""
    got = mole.handedness([3, 0, 1, 2], dict(enumerate(tuple(map(float, p)) for p in places if p is not None))
                          if all(p is not None for p in places) else
                          {k: tuple(map(float, p)) for k, p in enumerate(places) if p is not None})
    if not got:
        raise ValueError("the drawing does not say which hand it is")
    return "R" if got > 0 else "S"          # from the lowest the turn is against the clock, so from the other side with it


def letter(mol, n):
    """R or S of the atom n, from the hand in the SMILES of the record."""
    order, sign = mol.atoms[n - 1].stereo
    want = [mole.HYDROGEN if x.index is None else x.index for x in ranked(mol, n)]
    perm = [list(order).index(j) for j in want]
    odd = sum(perm[a] > perm[b] for a in range(4) for b in range(a + 1, 4)) % 2
    # sign is that of (first; the rest counterclockwise). The lowest goes first by three exchanges, which is odd.
    return "R" if sign * (-1 if odd else 1) * -1 > 0 else "S"


def in_space(mol, n, xyz=None):
    """The same letter, from the places of the atoms in space."""
    full, at = mole.solid(mol)
    at = np.asarray(at if xyz is None else xyz, float)
    free = [j for j in full._near(n - 1) if full.atoms[j].symbol == "H"]
    return turns([unit(at[free[0] if x.index is None else x.index] - at[n - 1]) for x in ranked(mol, n)])


def lying(mol, turn=0.0, tilt=0.0):
    """The places of the atoms with the longest side of the molecule across the page and the thinnest toward the reader. This
    is a turn and no mirror. turn and tilt are more turns, in degrees, about the upright and the level line."""
    full, xyz = mole.solid(mol)
    at = np.array(xyz)
    heavy = at[: len(mol.atoms)]
    at = at - heavy.mean(axis=0)
    _, _, v = np.linalg.svd(heavy - heavy.mean(axis=0))
    v = v * np.sign(np.linalg.det(v))
    a, b = math.radians(turn), math.radians(tilt)
    up = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
    level = np.array([[1, 0, 0], [0, math.cos(b), -math.sin(b)], [0, math.sin(b), math.cos(b)]])
    return at @ v.T @ up.T @ level.T


# ------------------------------------------------------------------------------------------------ molecules
def carvones():
    """The two records, and the places of their atoms: (R) as it lies well, and its picture in an upright mirror."""
    r, s = record("carvone-r"), record("carvone-s")
    xyz = lying(r, turn=20, tilt=-30)
    back = xyz * (-1, 1, 1)
    assert letter(r, 5) == in_space(r, 5, xyz) == "R" and letter(s, 5) == in_space(s, 5, back) == "S"
    return r, s, xyz, back


def draw(c, mol, x, y, bond=0.75, flip=False, turn=0.0, **kw):
    """A skeletal formula with its middle at (x, y). flip turns the drawing over and turn turns it on the page: the wedges follow from
    the hand of the record, so the molecule stays the same."""
    if kw.get("h"):
        mol = mol.with_hydrogens(kw.pop("h"))
    xy = np.asarray(mol.xy, float) * ((-1, 1) if flip else (1, 1))
    a = math.radians(turn)
    xy = xy @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]])
    mol = dataclasses.replace(mol, xy=[tuple(p) for p in xy])
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, **kw)


def star(c, p, r=0.2, colour=CENTRE, width=1.6):
    """The ring round a centre."""
    c.circle(tuple(p), r, n=40, color=colour, width=width)


def wedge(c, p, q, front=True, colour="ink"):
    """A bond from p to a group in front of the page (a full wedge) or behind it (a broken one)."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    n = np.array([-(q - p)[1], (q - p)[0]]) / np.linalg.norm(q - p)
    if front:
        c.path([tuple(p), tuple(q + 0.08 * n), tuple(q - 0.08 * n)], closed=True, color=colour, fill=colour, width=0.2)
        return
    for k in range(7):
        t = (k + 0.6) / 6.6
        c.segment(tuple(p + t * (q - p) - (0.015 + 0.08 * t) * n), tuple(p + t * (q - p) + (0.015 + 0.08 * t) * n), color=colour, width=0.9)


def torsion(a, b, c, d):
    """The angle in degrees between the bonds a-b and c-d, as seen along b-c. The arguments are places."""
    u, v, w = b - a, c - b, d - c
    return math.degrees(math.atan2(np.dot(np.linalg.norm(v) * u, np.cross(v, w)), np.dot(np.cross(u, v), np.cross(v, w))))


def turn_bond(mol, xyz, four, want=0.0):
    """The places after a turn about the bond between the second and the third atom of `four` (indices from 0), so that the four have the torsion
    `want`. The part behind the third atom turns, and no length and no hand changes."""
    a, b, c, d = four
    full = mole.solid(mol)[0]
    side, todo = {c}, [c]
    while todo:
        for j in full._near(todo.pop()):
            if j not in side and j != b:
                side.add(j)
                todo.append(j)
    assert b not in side and a not in side
    xyz = np.array(xyz, float)
    axis = unit(xyz[c] - xyz[b])
    for sense in (1, -1):
        t = math.radians(sense * (want - torsion(*(xyz[k] for k in four))))
        out = xyz.copy()
        for j in side:
            v = xyz[j] - xyz[c]
            out[j] = xyz[c] + v * math.cos(t) + np.cross(axis, v) * math.sin(t) + axis * np.dot(axis, v) * (1 - math.cos(t))
        if abs((torsion(*(out[k] for k in four)) - want + 180) % 360 - 180) < 0.01:
            return out
    raise ValueError("the turn does not give the torsion")


# ------------------------------------------------------------------------------------------------ things
def _put(o, m, s, pts):
    return [(o[0] + m * s * x, o[1] + s * y) for x, y in pts]


def glove(c, x, y, m=1, s=1.0, fill="#D9A15F", cuff="#8A5A34", turn=0.0, width=1.8):
    """The back of a glove or of a hand (cuff=None) with its thumb at the left for m=1, a right one, and at the right for m=-1. (x, y) is the
    middle of its lower side. It is about 0.9 s wide and 2.0 s high. turn turns it round (x, y)."""
    a = math.radians(turn)
    put = lambda pts: [(x + (p - x) * math.cos(a) - (q - y) * math.sin(a), y + (p - x) * math.sin(a) + (q - y) * math.cos(a)) for p, q in _put((x, y), m, s, pts)]
    way = lambda t, r: np.array([r * math.cos(math.radians(t)), r * math.sin(math.radians(t))])
    parts = [[(-0.42, 0.18), (0.42, 0.18), (0.4, 1.23), (-0.4, 1.23)]]
    for (u, v), b, length, r in (((-0.29, 1.18), 97, 0.55, 0.125), ((-0.09, 1.2), 91, 0.72, 0.125), ((0.12, 1.2), 87, 0.66, 0.125),
                                 ((0.31, 1.18), 80, 0.46, 0.11), ((-0.34, 0.63), 130, 0.62, 0.14)):
        top = np.array([u, v]) + way(b, length)
        parts.append([tuple(top + way(t, r)) for t in np.linspace(b - 90, b + 90, 20)] +
                     [tuple(np.array([u, v]) + way(t, r)) for t in np.linspace(b + 90, b + 270, 20)])
    for p in parts:
        c.path(put(p), closed=True, fill="ink", color="ink", width=width)
    for p in parts:
        c.path(put(p), closed=True, fill=fill, color=None)
    if cuff:
        c.path(put([(-0.46, 0), (0.46, 0), (0.46, 0.26), (-0.46, 0.26)]), closed=True, fill=cuff, color="ink", width=0.8)


SKIN = {1: tint(ONE, 0.6), -1: tint(OTHER, 0.6)}


def hand(c, x, y, m, s=0.95, **kw):
    """The back of a hand, a right one for m=1, in the colour of its side."""
    glove(c, x, y, m, s, fill=SKIN[m], cuff=None, **kw)


def bottle(c, x, y, label, s=1.0, fill="#B87B3D"):
    """A small brown bottle with a white label. (x, y) is the middle of its floor."""
    p = lambda pts: [(x + s * u, y + s * v) for u, v in pts]
    c.path(p([(-0.88, 0), (0.88, 0), (0.88, 1.5), (0.3, 1.8), (0.3, 2.1), (-0.3, 2.1), (-0.3, 1.8), (-0.88, 1.5)]), closed=True, fill=fill, color="ink", width=1.0)
    c.path(p([(-0.42, 2.1), (0.42, 2.1), (0.42, 2.5), (-0.42, 2.5)]), closed=True, fill="#3A3D42", color="ink", width=0.8)
    c.path(p([(-0.88, 0.35), (0.88, 0.35), (0.88, 1.2), (-0.88, 1.2)]), closed=True, fill="white", color="ink", width=0.6)
    words(c, x, y + 0.775 * s, label)


def dial(c, x, y, angle, r=0.6, colour=LIGHT):
    """What the eye sees behind the tube: the direction in which the light swings, angle degrees with the clock from the upright."""
    c.circle((x, y), r, n=60, color="muted", fill="white", width=0.8)
    for a, ink, w in ((0, "light", 1.4), (angle, colour, 2.0)):
        u = (0.86 * r * math.sin(math.radians(a)), 0.86 * r * math.cos(math.radians(a)))
        c.segment((x - u[0], y - u[1]), (x + u[0], y + u[1]), color=ink, width=w)


def sweep(c, x, y, r, a0, a1, colour=LIGHT, width=1.2):
    """An arrow round (x, y) from the angle a0 to a1, both with the clock from the top."""
    c.path([(x + r * math.sin(t), y + r * math.cos(t)) for t in np.radians(np.linspace(a0, a1, 40))], color=colour, width=width, arrow="->")


def eye(c, x, y, s=1.0, look=-1):
    """An eye from the side. It looks to the left for look=-1."""
    c.path([(x - 0.26 * s, y), (x, y + 0.16 * s), (x + 0.26 * s, y), (x, y - 0.16 * s)], closed=True, width=0.9, fill="white")
    c.circle((x + 0.08 * look * s, y), 0.085 * s, n=24, fill="ink", color=None)


# ------------------------------------------------------------------------------------------------ curves
def lorentz(lines, at, width=1.0):
    """The sum of all lines at the places `at`, each `width` wide at half its height. lines are pairs (place, area); the height of a line
    with the area 1 is 1."""
    at = np.asarray(at, float)
    return sum(h * (width / 2) ** 2 / ((at - p) ** 2 + (width / 2) ** 2) for p, h in lines)


def curve(c, x, y0, high, lines, low, up, width=1.0, most=None, colour=PROTON, line=1.1):
    """The curve of `lines` between the places low and up. x turns a place into centimetres. `most` is the height that reaches `high`."""
    at = np.unique(np.concatenate([np.linspace(low, up, 500), *(np.linspace(p - 4 * width, p + 4 * width, 81) for p, _ in lines)]))
    at = at[(at >= low) & (at <= up)]
    y = lorentz(lines, at, width)
    most = most or y.max()
    c.path([(x(a), y0 + high * min(b / most, 1.0)) for a, b in zip(at, y, strict=True)], color=colour, width=line)
    return most


def excess(a, b):
    """eq:hnd-areas for two areas."""
    return (a - b) / (a + b)


def two_lines(c, x0, x1, y0, high, left, right, name=None, places=(-14.0, 14.0), width=2.6, reach=34.0, most=1.0, colour=PROTON):
    """Two single lines of one group over an axis from x0 to x1, with their areas above them. The places are in Hz."""
    x = lambda v: x0 + (v + reach) / (2 * reach) * (x1 - x0)
    c.segment((x0, y0), (x1, y0), color="ink", width=0.6)
    lines = [(p, a) for p, a in zip(places, (left, right), strict=True) if a]
    curve(c, x, y0, high, lines, -reach, reach, width, most, colour)
    for p, a in lines:
        words(c, x(p), y0 + high * a / most + 0.24, name(a) if name else f"{a:.2f}")
    return x


__all__ = ["CARBON", "CENTRE", "FULL", "GREY", "LIGHT", "MAPS", "ONE", "OTHER", "OUT", "PROTON", "RIGHT", "SKIN", "STEP", "STRUT", "Sheet", "WIDE", "WRONG", "bottle", "box",
           "carbon_lines", "carvones", "chem", "cross", "curve", "dial", "draw", "excess", "eye", "figure", "glove", "hand", "hook", "in_space", "it", "letter",
           "link", "lorentz", "lying", "math", "models", "mole", "molecules", "np", "page", "physics", "ranked", "record", "rows", "sign", "star", "strip", "sweep", "tint",
           "torsion", "turn_bond", "two_lines", "unit", "wedge", "words"]
