"""Shared by the figures of O1, Chapter 8 "SN2 and SN1": the numbers of the school of Ingold, the steps from their records with
the partner that comes in blue and the one that goes in brown, and molecules drawn as large as the room that they take.

    m = step("hydroxide-and-bromomethane")
    d, at = state(c, m, 1, 0.4, 2.0)
    mark(c, at(2), IN)                 # a light spot behind the atom 2
"""

import csv
import math
import os

import numpy as np
from _o1 import CENTRE, IN, OUT, RIGHT, STRUT, WRONG, page, put, state, tint
from _o1_charge import RADIUS, _area, _contours

from chb import molecule as mo
from chb.figlib import models, molecules
from chb.figlib.tikz import FILL

R = 8.314462618



def table(name, part):
    """The rows of a table of data/O1/, typed from the pages of the papers."""
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "O1", name, "extract", part + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


# Hughes, Juliusburger, Masterman, Topley and Weiss (1935), 10^-5 mol/(L s) at 30.0 °C, 0.1377 mol/L of 2-iodooctane and 0.160 mol/L of iodide
COMPARED = [(r["experiment"], r["count"], float(r["rate_1e-5_mol_per_l_s"])) for r in table("hughes-1935", "compared")]
EXCHANGE = tuple(v for _, w, v in COMPARED if w == "exchange")
TURNING = tuple(v for _, w, v in COMPARED if w == "inversion")

HAND, TURNED = IN, "#BE123C"                 # the first hand and the turned one


def step(name):
    return molecules.mechanism(f"mechanisms/{name}.yaml")


def words(c, x, y, text, colour="ink", pos="center", **kw):
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, gap=0, **kw)


def way(c, x, y, length=0.9, colour="ink"):
    """The arrow of a reaction, with its left end at x."""
    c.path([(x, y), (x + length, y)], color=colour, width=0.8, arrow="->")
    return x + length


def mark(c, p, colour, r=0.36, k=0.82):
    """A light spot behind an atom, in the colour of its part."""
    c.circle(p, r, n=48, fill=tint(colour, k), color=None, layer=FILL)


def roles(c, at, comes, centre, goes):
    """The three light spots of an exchange: the atom that comes in, the carbon, and the atom that goes."""
    for n, colour in ((comes, IN), (centre, CENTRE), (goes, OUT)):
        mark(c, at(n), colour)


def arrow(c, p, q, colour="ink", width=1.0):
    c.path([p, q], color=colour, width=width, arrow="->")


def dash(c, p, q, colour="muted", width=0.7):
    c.segment(p, q, color=colour, width=width, dash="dashed")


def seen(places, radii, turn, tilt, h=0.03):
    """The part of each ball that a reader sees, as closed curves in angstroms: the places on the page where it is in front."""
    p = models.view(np.asarray(places, float), turn, tilt)
    r = np.asarray(radii, float)
    lo, hi = (p[:, :2] - r[:, None]).min(axis=0) - 0.2, (p[:, :2] + r[:, None]).max(axis=0) + 0.2
    x, y = np.arange(lo[0], hi[0] + h, h), np.arange(lo[1], hi[1] + h, h)
    X, Y = np.meshgrid(x, y)
    d2 = (X[..., None] - p[:, 0]) ** 2 + (Y[..., None] - p[:, 1]) ** 2
    front = p[:, 2] + np.sqrt(np.maximum(r ** 2 - d2, 0))
    rim = r - np.sqrt(d2)
    out = []
    for i in range(len(r)):                          # how far inside the visible part: the distance to the own rim or to that of a ball in front
        f = rim[..., i].copy()
        for j in range(len(r)):
            if j != i:
                g = np.where(rim[..., j] > 0, np.maximum(front[..., i] - front[..., j], -rim[..., j]), np.where(front[..., j] > front[..., i], -rim[..., j], 9.0))
                f = np.where(rim[..., i] > 0, np.minimum(f, g), f)
        out.append(_contours(x, y, f))
    return p, out


PAINT = {"H": "#FFFFFF", "C": "#9CA3AF", "Br": "#A45A2A", "O": "#D9534F", "I": "#7C4D9E"}


def crowd(c, mol, at, scale, turn, tilt, green=(), xyz=None, leave=()):
    """A molecule with each atom as large as the room that it takes. The atoms in green (numbers from 1) have the colour of the
    centre. Gives the places on the page."""
    full, places = mo.solid(mol)
    places = np.asarray(places if xyz is None else xyz, float)
    keep = [i for i in range(len(full.atoms)) if i + 1 not in leave]
    p, shapes = seen(places[keep], [RADIUS[full.atoms[i].symbol] for i in keep], turn, tilt)
    at = np.asarray(at, float)
    order = np.argsort(p[:, 2])
    for k in order:
        i = keep[k]
        colour = "#34B3A0" if i + 1 in green else PAINT[full.atoms[i].symbol]
        for line in shapes[k]:
            if abs(_area(line)) > 0.02:
                c.path(at + scale * np.asarray(line), closed=True, fill=colour, color="ink", width=0.55)
    return at + scale * p[:, :2]


def carry(mol, centre, axis, to=(-1.0, 0.0, 0.0), roll=None):
    """The places of a molecule with the atom `centre` at the origin and the bond centre-axis along `to`. roll is an atom that
    then stands as high as it can."""
    full, places = mo.solid(mol)
    p = np.asarray(places, float)
    p = p - p[centre - 1]
    a, b = p[axis - 1] / np.linalg.norm(p[axis - 1]), np.asarray(to, float) / np.linalg.norm(to)
    v, s = np.cross(a, b), float(a @ b)
    if s < -0.99999:
        side = np.cross(a, [0, 1, 0] if abs(a[1]) < 0.9 else [1, 0, 0])
        side /= np.linalg.norm(side)
        m = 2 * np.outer(side, side) - np.eye(3)
    else:
        k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
        m = np.eye(3) + k + k @ k / (1 + s)
    p = p @ m.T
    if roll:
        q = p[roll - 1] - (p[roll - 1] @ b) * b
        up = np.array([0.0, 1.0, 0.0]) if abs(b[1]) < 0.9 else np.array([1.0, 0, 0])
        up = up - (up @ b) * b
        up /= np.linalg.norm(up)
        q /= np.linalg.norm(q)
        t = math.atan2(np.cross(q, up) @ b, q @ up)
        k = np.array([[0, -b[2], b[1]], [b[2], 0, -b[0]], [-b[1], b[0], 0]])
        m = np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * k @ k
        p = p @ m.T
    return full, p


DOORS = ("bromomethane", "bromoethane", "1-bromopropane", "1-bromo-2-methylpropane", "1-bromo-2-2-dimethylpropane")


def share(full, places, i):
    """The part of the disc of atom i (from 0) that a reader sees from the front, on a grid."""
    r = np.array([RADIUS[a.symbol] for a in full.atoms])
    g = (np.arange(160) + 0.5) / 80 - 1
    X, Y = np.meshgrid(places[i][0] + r[i] * g, places[i][1] + r[i] * g)
    d2 = (X[..., None] - places[:, 0]) ** 2 + (Y[..., None] - places[:, 1]) ** 2
    front = np.where(d2 < r ** 2, places[:, 2] + np.sqrt(np.maximum(r ** 2 - d2, 0)), -50.0)
    inside = d2[..., i] < r[i] ** 2
    return float((front.argmax(axis=-1) == i)[inside].mean())


def door(name):
    """A bromide seen from the side away from its bromine atom, which lies straight behind the carbon atom at the origin. The next atom
    stands above it. The chain has a staggered shape, the one in which the reader sees most of that carbon atom. Gives the record, the full molecule, the places, the numbers (from 1)
    of the carbon atom and of the next one, the atoms that turn with the chain, and the visible part."""
    record = molecules.structure(f"structures/{name}.yaml")
    full, _ = mo.solid(record)
    near = lambda i: [b.b if b.a == i else b.a for b in full.bonds if i in (b.a, b.b)]
    bromine = next(i for i, a in enumerate(full.atoms) if a.symbol == "Br")
    first = near(bromine)[0]
    nexts = [j for j in near(first) if full.atoms[j].symbol == "C"]
    if len(nexts) != 1:
        full, p = carry(record, first + 1, bromine + 1, to=(0, 0, -1), roll=near(first)[0] + 1 if near(first)[0] != bromine else near(first)[1] + 1)
        return record, full, p, first + 1, None, [], share(full, p, first)
    second = nexts[0]
    full, p = carry(record, first + 1, bromine + 1, to=(0, 0, -1), roll=second + 1)
    moving, todo = {second}, [second]
    while todo:
        for j in near(todo.pop()):
            if j != first and j not in moving:
                moving.add(j)
                todo.append(j)
    moving = sorted(moving - {second})
    around = [j for j in near(second) if j != first]
    shapes = [chain(p, first, second, moving, 180 - torsion(p[bromine], p[first], p[second], p[j])) for j in around]
    best = max(shapes, key=lambda q: round(share(full, q, first), 4))
    return record, full, best, first + 1, second + 1, [i + 1 for i in moving], share(full, best, first)


def torsion(a, b, c, d):
    """The angle in degrees between the bonds b-a and c-d, seen along b-c, and counted as `chain` turns."""
    axis = (c - b) / np.linalg.norm(c - b)
    u, v = (a - b) - (a - b) @ axis * axis, (d - c) - (d - c) @ axis * axis
    return math.degrees(math.atan2(np.cross(u, v) @ axis, u @ v))


def chain(p, first, second, moving, angle):
    """The places after a turn of the atoms `moving` about the bond first-second, all numbers from 0."""
    axis = (p[second] - p[first]) / np.linalg.norm(p[second] - p[first])
    t, q, v = math.radians(angle), p.copy(), p[moving] - p[first]
    q[moving] = p[first] + v * math.cos(t) + np.cross(axis, v) * math.sin(t) + np.outer(v @ axis, axis) * (1 - math.cos(t))
    return q


def ball(c, p, r, colour, text="", ink="white", edge="ink"):
    c.circle(p, r, fill=colour, color=edge, width=0.6, n=48)
    if text:
        c.text(p, text, color=ink)


WIDTH = {"H": 0.74, "O": 0.74, "C": 0.65, "N": 0.73, "I": 0.36, "B": 0.62, "r": 0.38, "l": 0.28, "S": 0.51, "R": 0.64, "(": 0.33, ")": 0.33, "+": 0.42,
         "-": 0.42, "2": 0.35, "3": 0.35}          # the letters of the text face, in units of its size


def wide(text):
    """The width of a formula in centimetres."""
    return 0.316 * sum(WIDTH.get(s, 0) for s in text.replace(r"\mathrm", ""))


def pieces(c, x, y, parts, gap=0.06, bond=0.36):
    """A line of letters from x to the right. Each part is (letters, colour), or "-" for a bond, or ":" for a pair of electrons in the
    colour of the part before or after. Gives the right end, and the middle of each part."""
    spots = []
    for k, part in enumerate(parts):
        if part == "-":
            c.segment((x + gap, y), (x + gap + bond, y), color="ink", width=1.0)
            spots.append(x + gap + bond / 2)
            x += bond + 2 * gap
        elif isinstance(part, str):
            colour = next(parts[j][1] for j in (k - 1, k + 1) if 0 <= j < len(parts) and parts[j] not in ("-", ":"))
            for s in (0.085, -0.085):
                c.circle((x + 0.09, y + s), 0.036, fill=colour, color=None, n=20)
            spots.append(x + 0.09)
            x += 0.2
        else:
            text, colour = part
            w = wide(text)
            c.label((x + w / 2, y), text, pos="center", color=colour, box=(w, 0.3))
            spots.append(x + w / 2)
            x += w
    return x, spots


def umbrella(n):
    """The five atoms of an exchange at a CH3 group, in angstroms: O, C, Br and the three H. n is the part of the new bond, from 0 to 1, and 1 - n is
    the part of the old one. The rule: a bond of the part n is longer by 0.6 ln(1/n), and the lean of the hydrogen atoms goes with
    n - (1 - n). It is a rule for a drawing and not a measurement."""
    far = lambda full, part: full + 0.6 * math.log(1 / max(part, 1e-3))
    lean = 1.09 / 3 * (2 * n - 1)
    out = math.sqrt(1.09 ** 2 - lean ** 2)
    hydrogens = [(lean, out * math.cos(math.radians(a)), out * math.sin(math.radians(a))) for a in (0, 120, 240)]
    return [(-far(1.43, n), 0.0, 0.0), (0.0, 0.0, 0.0), (far(1.94, 1 - n), 0.0, 0.0), *hydrogens]


__all__ = ["CENTRE", "COMPARED", "DOORS", "EXCHANGE", "HAND", "IN", "OUT", "PAINT", "R", "RADIUS", "RIGHT", "STRUT", "TURNED", "TURNING", "WRONG", "arrow", "ball",
           "carry", "chain", "crowd", "dash", "door", "mark", "page", "pieces", "put", "roles", "seen", "share", "state", "step", "table", "tint", "umbrella", "way", "words"]
