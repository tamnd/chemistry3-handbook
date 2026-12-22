"""Shared by the figures of F4 Chapter 11: the ranking of the neighbours of a centre, the letters R, S, E and Z, and the
drawing of a ranking as a tournament.

The letters are never written by hand. `ranked` compares the branches of a centre sphere by sphere by atomic number, with the
copy atoms of double bonds and rings, and `letter` adds the places in space. This is the part of the rules of Cahn, Ingold and
Prelog that the chapter teaches. A tie that needs a later rule (isotopes, or a difference of two hands only) stops the program.
"""

import functools
import math
import re
from dataclasses import dataclass, field

import numpy as np
from _f4_06 import GROUPS, bond, clear, group, page, polar, unit, width

from chb import molecule as mole
from chb.figlib import elements, molecules, tint
from chb.figlib.tikz import PT

COLOURS = "real"
GOOD, BAD = "#0F6868", "#BE123C"
PLACE = {1: "#B45309", 2: "#0F6868", 3: "#1D4ED8", 4: "#475569"}        # the colours of the ranks
Z = {"H": 1, "C": 6, "N": 7, "O": 8, "F": 9, "P": 15, "S": 16, "Cl": 17, "Br": 35, "I": 53}
DEEP = 9                                                                # spheres that are looked at

GROUPS.update({"SH": ["S", "H"], "CH2SH": ["C", "H2", "S", "H"], "CH2CH3": ["C", "H2", "C", "H3"], "OCH3": ["O", "C", "H3"],
               "CH2Cl": ["C", "H2", "Cl"], "CH2F": ["C", "H2", "F"], "CH2NH2": ["C", "H2", "N", "H2"], "I": ["I"],
               "CH(OH)": ["C", "H", "(", "O", "H", ")"], "CONH2": ["C", "O", "N", "H2"], "CN": ["C", "N"]})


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


def ends_of(mol, a, b):
    """The higher neighbour at each end of the double bond a=b (numbers), or None when an end has two equal groups."""
    out = []
    for i, j in ((a - 1, b - 1), (b - 1, a - 1)):
        two = branches(mol, i, without=j)
        out.append(two[0] if len(two) == 2 and decided(*two) else None)
    return out


def e_or_z(mol, a, b):
    """E or Z of a double bond from the drawing in the record, None when it needs no letter."""
    x, y = ends_of(mol, a, b)
    if x is None or y is None:
        return None
    p, q, u, v = (np.asarray(mol.xy[k], float) for k in (a - 1, b - 1, x.index, y.index))

    def side(r):
        d = q - p
        return d[0] * (r - p)[1] - d[1] * (r - p)[0]

    return "Z" if side(u) * side(v) > 0 else "E"


@functools.cache
def of_groups(*smiles):
    """A carbon atom (number 1) with groups that are written as SMILES, "[H]" for hydrogen."""
    return mole.read("C" + "".join(f"({s})" for s in smiles if s != "[H]"))


SMILES = {"H": "[H]", "CH3": "C", "NH2": "N", "COOH": "C(=O)O", "OH": "O", "CHO": "C=O", "CH2OH": "CO", "CH2SH": "CS",
          "CH2CH3": "CC", "CH(CH3)2": "C(C)C", "F": "F", "Cl": "Cl", "Br": "Br", "I": "I", "SH": "S", "OCH3": "OC",
          "CH2Cl": "CCl", "CH2F": "CF", "CH2NH2": "CN", "CONH2": "C(=O)N", "CN": "C#N"}


def order(names):
    """The names of four different groups, the highest first."""
    mol = of_groups(*(SMILES[k] for k in names))
    four, where, at = ranked(mol, 1), {}, 1
    for k in names:                     # the index of the first atom of each group
        if k == "H":
            where[None] = k
            continue
        where[at] = k
        at += len(mole.read(SMILES[k]).atoms)
    return [where[x.index] for x in four]


# the six molecules of the first problem: name, length of a bond in the drawing, numbers of the centres
EIGHT = {"structures/propane-1-2-diol.yaml": ("propane-1,2-diol", 0.62, [2]), "structures/thymol.yaml": ("thymol", 0.62, []),
         "structures/camphor.yaml": ("camphor", 0.66, [4, 7]), "structures/ascorbic-acid.yaml": ("ascorbic acid", 0.62, [2, 3]),
         "structures/naproxen.yaml": ("naproxen", 0.62, [9]), "structures/aspartame.yaml": ("aspartame", 0.6, [5, 16])}


def flat(mol):
    """The molecule of the record on the same corners, without a wedge."""
    out = mole.read(re.sub(r"\[C@+(H?)\]", "C", mol.smiles))
    assert len(out.atoms) == len(mol.atoms) and out.formula == mol.formula
    out.xy = mol.xy
    return out


# ------------------------------------------------------------------------------------------------ one centre with its ranks
def badge(c, p, n, r=0.17, color=None):
    """The place of a group in the ranking: a disc with 1, 2, 3 or 4."""
    c.circle(p, r, n=36, fill=color or PLACE[n], color="white", width=0.7)
    c.text(p, rf"\textbf{{{n}}}", color="white")


def note(c, p, words, color="mutedtext", **kw):
    """Words under a drawing, on one line with their neighbours."""
    c.text(p, rf"\strut {words}", color=color, **kw)


def card(c, x0, y0, x1, y1, color="ink", fill="white"):
    """A label or a sheet of paper."""
    c.rounded_rect(x0, y0, x1, y1, 0.12, fill=fill, color=color, width=0.8)


DEPTH = {"-": 0.0, "w": 0.8, "h": -0.8, "~": 0.0}


def drawn(groups):
    """The letter that a wedge drawing shows: {name: (angle, kind of line)}."""
    return turns([(*polar(groups[k][0]), DEPTH[groups[k][1]]) for k in order(tuple(groups))])


def centre(c, at, groups, want=None, size=0.85, ranks=True, turn=False, corner=True, away=0.36):
    """A carbon with four groups as in `_f4_06.hand`, with the ranks beside the groups. want is the letter that the figure
    says; without it four plain lines are allowed. turn=True adds the arrow from 1 over 2 to 3."""
    o = np.asarray(at, float)
    if want and drawn(groups) != want:
        raise ValueError(f"the drawing shows {drawn(groups)}, and the figure says {want}: {groups}")
    rank = {k: n for n, k in enumerate(order(tuple(groups)), 1)} if ranks else {}
    for k, (a, kind) in groups.items():
        end = o + polar(a, size)
        left = math.cos(math.radians(a)) < -0.35
        box = group(c, end, k, "left" if left else "right")
        bond(c, o, end - clear(end, o, box) * unit(end - o), kind)
        if ranks:
            w = width(k)
            own = box[2] - box[0]
            far = (own / 2 + 0.24) if abs(math.cos(math.radians(a))) < 0.35 else 0
            q = end + (0, away * (1 if math.sin(math.radians(a)) > -0.3 else -1))
            if far and w > own + 0.05:
                q = end + (0, away * (1 if math.sin(math.radians(a)) > 0 else -1))
            badge(c, q, rank[k])
    if not corner:
        c.circle(o, 0.05, n=16, color="ink", fill="ink")
    if turn:
        three = [groups[k][0] for k in order(tuple(groups))[:3]]
        around(c, o, three, clockwise(*three), 0.42 * size)


def clockwise(a, b, over):
    """True when the way on the paper from the angle a over b to the third angle goes with the clock."""
    return (a - b) % 360 < (a - over) % 360


def around(c, o, angles, clock, r, color=None, width=1.6, gap=14):
    """An arrow round o from the first angle over the second to the third, with the clock or against it."""
    a, _, b = angles
    span = (a - b) % 360 if clock else (b - a) % 360
    s = -1 if clock else 1
    t = np.radians(np.linspace(a + s * gap, a + s * (span - gap), 50))
    pts = [np.asarray(o, float) + r * np.array([math.cos(x), math.sin(x)]) for x in t]
    color = color or (GOOD if clock else BAD)
    c.path(pts[:-5], color=color, width=width)
    c.arrow(tuple(pts[-9]), tuple(pts[-1]), color=color, width=width)


def in_cross(smiles, chain, rows):
    """The letters of a cross. chain has the numbers of the atoms from above to below, both ends too. rows has for each centre
    the side ("left" or "right") on which its group stands; the hydrogen is on the other side."""
    mol, out = mole.read(smiles), ""
    for k, side in enumerate(rows, 1):
        n, x = chain[k], -1 if side == "left" else 1
        at = {chain[k - 1] - 1: (0, 1, -0.8), chain[k + 1] - 1: (0, -1, -0.8), None: (-x, 0, 0.8)}
        out += turns([at.get(b.index, (x, 0, 0.8)) for b in ranked(mol, n)])
    return out


def higher(a, b):
    """The one of two group names that has the higher rank at the end of a double bond, None when they are equal."""
    if a == b:
        return None
    if "H" in (a, b):
        return b if a == "H" else a
    first = branches(of_groups(SMILES[a], SMILES[b]), 0)[0].index
    return a if first == 1 else b


def sides(left, right):
    """E or Z of a double bond that lies across the page. left and right are (group above, group below)."""
    p, q = higher(*left), higher(*right)
    if p is None or q is None:
        return None
    return "Z" if left.index(p) == right.index(q) else "E"


def double(c, at, left, right, want, size=0.85, ranks=True, half=0.5, gap=0.075):
    """A double bond across the page with four groups, and the higher one of each end marked. want is E, Z or None."""
    if sides(left, right) != want:
        raise ValueError(f"the drawing shows {sides(left, right)}, and the figure says {want}: {left} {right}")
    o = np.asarray(at, float)
    for y in (gap, -gap):
        c.segment(o + (-half, y), o + (half, y), width=1.0)
    for s, two in ((-1, left), (1, right)):
        for up, name in zip((1, -1), two):
            a = 90 - s * 90 + s * up * 60
            p = o + (s * half, 0)
            end = p + polar(a, size)
            box = group(c, end, name, "left" if s < 0 else "right")
            bond(c, p, end - clear(end, p, box) * unit(end - p), "-")
            if ranks and higher(*two) == name:
                badge(c, end + (0, 0.36 * up), 1)


# ------------------------------------------------------------------------------------------------ the tournament
R = 0.215                                       # the radius of the disc of an atom


def disc(c, p, symbol, copy=False, r=R):
    """An atom of a branch. A copy atom is a ring with a broken edge."""
    if copy:
        c.circle(p, r, n=40, fill="white", color="muted", width=0.9, dash="dashed")
        c.text(p, symbol, color="mutedtext")
        return
    c.circle(p, r, n=40, fill=elements.colour(symbol), color="ink", width=0.6)
    c.text(p, symbol, color=elements.ink(symbol))


def sphere(node, d):
    """The sets of atoms in sphere d behind the node, in the order in which they are compared, as nodes."""
    if d == 1:
        return [sorted(in_order(node.below, 0), key=lambda x: (-x.z, x.copy))]
    return [s for x in in_order(node.below, d - 1) for s in sphere(x, d - 1)]


def tournament(c, at, four, names, step=(1.35, 1.75, 1.75), row=0.78, heads=True, start=1.35, last=None, names_at=None):
    """The ranking as rounds: a row for each group, the highest above. A row goes on to the next round only when it had an
    equal in the last one. names are the names of the groups in the order of `four`; None leaves the place free.
    Gives the places of the rows and the x of the ranks."""
    x0, y0 = at
    rounds = [1] * 4
    for k in range(4):
        rounds[k] = max(decided(four[k], four[j]) for j in range(4) if j != k)
    most = max(rounds)
    xs = [x0 + start]
    for w in step[1:most]:
        xs.append(xs[-1] + w)
    end = last or xs[-1] + (1.0 if most > 1 else 0.75)
    ys = [y0 - k * row for k in range(4)]
    for k, node in enumerate(four):
        y = ys[k]
        c.segment((x0 + start - 0.55, y), (end - 0.2, y), color="light", width=0.8, layer=0)
        if names[k]:
            if names[k] in GROUPS:
                group(c, (x0 + 0.1, y), names[k])
            else:
                c.text((x0 + 0.02, y), names[k], pos="e")
        disc(c, (xs[0], y), node.symbol)
        for d in range(1, rounds[k]):
            some = [s for s in sphere(node, d) if s] or [[]]
            mates = [four[j] for j in range(4) if j != k and (decided(node, four[j]) or 99) > d]
            show = 1
            for j, s in enumerate(some):                # as many sets as the comparison needs
                if any(len(m := [t for t in sphere(z, d) if t]) <= j or [a.z for a in m[j]] != [a.z for a in s] for z in mates):
                    show = j + 1
                    break
            else:
                show = len(some)
            for j, s in enumerate(some[:show]):
                for m, a in enumerate(s):
                    disc(c, (xs[d] + (m - (len(s) - 1) / 2) * 0.47 + j * 1.6, y), a.symbol, a.copy)
        badge(c, (end, y), k + 1, 0.19)
    if heads:
        for x, words in zip(xs, ("sphere 1", "sphere 2", "sphere 3", "sphere 4")):
            note(c, (x, y0 + 0.55), words)
        note(c, (end, y0 + 0.55), "rank")
    return ys, xs, end


__all__ = ["BAD", "EIGHT", "GOOD", "GROUPS", "PLACE", "around", "badge", "branches", "card", "centre", "centres", "clockwise", "decided", "disc", "double", "drawn", "e_or_z",
           "ends_of", "flat", "higher", "in_cross", "in_space", "letter", "lying", "note", "molecules", "of_groups", "order", "page", "ranked", "sets", "sides", "sphere", "tint", "tournament", "turns", "unit", "PT"]
