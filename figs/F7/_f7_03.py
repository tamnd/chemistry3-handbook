"""Shared by the figures of F7, Chapter 3: arrows that belong to a molecule, the square sheet with four flaps in space and from the top,
the atoms of quartz, and small signs for yes and no."""

import math

import numpy as np
from _f7 import IMPROPER, INVERSION, MIRROR, RIGHT, SAME, TURN, WRONG, _spot, page
from _f7_01 import DARK, PAPER, SHADE, cross, hook
from _f7_02 import elems, read, upright

from chb.figlib import models
from chb.molecule import solid

RED, GHOST = "#BE123C", "#9CA3AF"                                  # an arrow of a molecule, and one at a wrong place
E3 = np.eye(3)
FLAT = np.diag([1.0, -1.0, 1.0])                                    # the mirror that lies flat, y upright


def spin(deg, way=(0, 1, 0)):
    """The matrix of a turn about way, against the clock when way points at you."""
    k, a = np.asarray(way, float) / np.linalg.norm(way), math.radians(deg)
    s = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(a) * s + (1 - math.cos(a)) * s @ s


def dart(c, v, tail, head, color=RED, width=2.2, lift=0.0):
    """An arrow in space as a part for `more`. lift brings it to the front."""
    (p, z), (q, w) = _spot(tail, *v), _spot(head, *v)
    return [((z + w) / 2 + lift, lambda: c.arrow(p, q, color=color, width=width))]


def shown(c, model, v, more=(), parts=()):
    """A molecule with parts of its own beside the elements of `elems`."""
    models.molecule(c, model[0], v[0], v[1], scale=v[2], at=v[3], xyz=model[1], more=[*elems(c, v, parts), *more])


def symbols(model):
    return [a.symbol for a in solid(model[0])[0].atoms]


def pointing(name, symbol, up=True):
    """A molecule of the handbook, turned so that the sum of its bonds to the atoms with this symbol points up, or down with up=False."""
    mol, xyz = read(name)
    names = symbols((mol, xyz))
    hub = next(xyz[k] for k, s in enumerate(names) if s != symbol and s != "H")
    way = sum(xyz[k] - hub for k, s in enumerate(names) if s == symbol)
    return mol, upright(xyz, way if up else -way)


FOOT = {"right": (1.0, 0.38), "left": (-1.0, -0.38), "middle": (0.31, -0.31)}
ALTERNATE = (1, -1, 1, -1)


def flaps(signs=ALTERNATE, end="right", high=0.62):
    """The four flaps of a square sheet with half side 1, as (four corners in space, sign, side). A side is seen from outside, and y is
    upright. Side 0 is at the right, and the next ones follow against the clock from the top."""
    out = []
    for k, up in enumerate(signs):
        a = math.radians(90 * k)
        feet = [(math.cos(a) - t * math.sin(a), math.sin(a) + t * math.cos(a)) for t in FOOT[end]]
        (px, py), (qx, qy) = feet
        out.append((np.array([(px, 0, -py), (qx, 0, -qy), (qx, up * high, -qy), (px, up * high, -py)]), up, k))
    return out


def sheet(c, v, signs=ALTERNATE, move=E3, end="right", ghost=None, dot=None, high=0.62, fill=PAPER, dark=SHADE):
    """The sheet with its flaps after the move. ghost is a list of flaps, already moved, that are drawn with a broken red line. dot = k
    puts a mark on flap k."""
    move = np.asarray(move, float)
    square = np.array([(-1, 0, 1), (1, 0, 1), (1, 0, -1), (-1, 0, -1)], float) @ move.T
    parts = [(1, [_spot(p, *v)[0] for p in square], fill, 1.1, "solid", DARK)]
    for corners, _, k in flaps(signs, end, high):
        p = corners @ move.T
        base, top = p[:2].mean(axis=0), p[2:].mean(axis=0)
        back = _spot(base, *v)[1] < 0
        up = _spot(top, *v)[0][1] > _spot(base, *v)[0][1]
        pts = [_spot(q, *v)[0] for q in p]
        parts.append((0 if back and not up else 2 if back else 3, pts, dark, 1.1, "solid", DARK))
        if back and not up:
            parts.append((4, pts, None, 0.7, "dashed", DARK))
        if dot == k:
            parts.append((5, [_spot(p.mean(axis=0), *v)[0]], RED, 0, "", None))
    for p in ghost or ():
        parts.append((6, [_spot(q, *v)[0] for q in p], None, 1.3, "dashed", RED))
    for _, pts, inside, width, dash, line in sorted(parts, key=lambda t: t[0]):
        if len(pts) == 1:
            c.circle(pts[0], 0.09, fill=inside, color=None)
        else:
            c.path(pts, closed=True, color=line, fill=inside, width=width, dash=dash)


def lost(move, signs=ALTERNATE, end="right"):
    """The flaps that a move carries to places where the sheet has none of its own."""
    own = [p.mean(axis=0) for p, _, _ in flaps(signs, end)]
    moved = [p @ np.asarray(move, float).T for p, _, _ in flaps(signs, end)]
    return [p for p in moved if min(np.linalg.norm(p.mean(axis=0) - q) for q in own) > 1e-6]


def top(c, at, r, signs=ALTERNATE, end="right", turn=0.0, dot=None, words=True):
    """The sheet from the top: a filled strip goes up, an open one goes down, and the sign + or - stands beside it."""
    def put(x, y):
        a = math.radians(turn)
        return at[0] + r * (x * math.cos(a) - y * math.sin(a)), at[1] + r * (x * math.sin(a) + y * math.cos(a))
    c.path([put(x, y) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))], closed=True, color=DARK, fill=PAPER, width=1.1)
    for k, up in enumerate(signs):
        a = math.radians(90 * k)
        lay = lambda s, t, a=a: put(s * math.cos(a) - t * math.sin(a), s * math.sin(a) + t * math.cos(a))
        lo, hi = sorted(FOOT[end])
        c.path([lay(1, lo), lay(1, hi), lay(1.24, hi), lay(1.24, lo)], closed=True, color=DARK, fill=DARK if up > 0 else "white", width=1.1)
        if words:
            c.label(lay(1.55, (lo + hi) / 2), "+" if up > 0 else "-", pos="center")
        if dot == k:
            c.circle(lay(0.75, (lo + hi) / 2), 0.09, fill=RED, color=None)


A, C = 4.913437, 5.405118                                          # quartz: the edges of the cell in angstroms, entry cod9013321
SI, OX = (0.47, 0.0, 2 / 3), (0.41460, 0.26780, 0.78543)
OPS = [lambda x, y, z: (x, y, z), lambda x, y, z: (-y, x - y, z + 2 / 3), lambda x, y, z: (-x + y, -x, z + 1 / 3),
       lambda x, y, z: (y, x, -z), lambda x, y, z: (-x, -x + y, 2 / 3 - z), lambda x, y, z: (x - y, -y, 1 / 3 - z)]


def quartz(cells=2, layers=(0,)):
    """The atoms of quartz as (symbol, place) with the main axis along z, and the Si-O bonds as pairs of numbers."""
    atoms, seen = [], set()
    for symbol, start in (("Si", SI), ("O", OX)):
        for op in OPS:
            f = [t % 1 for t in op(*start)]
            f = [0.0 if t > 0.9999 else t for t in f]
            for i in range(-cells, cells + 1):
                for j in range(-cells, cells + 1):
                    for k in layers:
                        x, y, z = f[0] + i, f[1] + j, f[2] + k
                        p = (A * (x - y / 2), A * y * math.sqrt(3) / 2, C * z)
                        key = (symbol, *(round(t, 2) + 0.0 for t in p))
                        if key not in seen:
                            seen.add(key)
                            atoms.append((symbol, np.array(p)))
    xyz = np.array([p for _, p in atoms])
    si = [n for n, a in enumerate(atoms) if a[0] == "Si"]
    ox = [n for n, a in enumerate(atoms) if a[0] == "O"]
    bonds = [(i, j) for i in si for j in ox if np.linalg.norm(xyz[i] - xyz[j]) < 1.75]
    return atoms, bonds


def tag(c, at, yes, s=0.2):
    (hook if yes else cross)(c, at, s) if yes else cross(c, at, 0.85 * s)


__all__ = ["ALTERNATE", "C", "DARK", "E3", "FLAT", "GHOST", "IMPROPER", "INVERSION", "MIRROR", "PAPER", "RED", "RIGHT", "SAME", "SHADE", "TURN", "WRONG", "cross", "dart", "flaps", "hook",
           "lost", "page", "pointing", "quartz", "sheet", "shown", "spin", "symbols", "tag", "top"]
