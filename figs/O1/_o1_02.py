"""Shared by the figures of O1 Chapter 2: the groups of a molecule, found in its record, with their marks on a drawing, and
the numbers of the chapter from data/O1.

`groups` reads the bonds and not the name, so a figure that marks a group cannot mark another thing. The colours are those
of F4 Chapter 9, and a word always stands beside the colour.
"""

import csv
from collections import namedtuple
from dataclasses import replace

import numpy as np
from _o1 import RIGHT, STRUT, WRONG, cross, hook, page, put, tint
from _o1_ideas import box, link
from chb.figlib import elements as el
from chb.figlib import models, molecules
from chb.figlib.tikz import FILL, Canvas

BOND = molecules.BOND
GREY = "#475569"
FAMILY = {"alkane": "#475569", "alcohol": "#1D4ED8", "acid": "#BE123C"}
TOUCH = {"H": 1.20, "C": 1.70, "N": 1.60, "O": 1.55}      # half the distance at which two molecules touch, in angstroms
Kind = namedtuple("Kind", "colour name")
KINDS = {
    "acid": Kind("#BE123C", "acid"),
    "ester": Kind("#B45309", "ester"),
    "amide": Kind("#7C3AED", "amide"),
    "nitrile": Kind("#4338CA", "nitrile"),
    "aldehyde": Kind("#A21CAF", "aldehyde"),
    "ketone": Kind("#0F6868", "ketone"),
    "alcohol": Kind("#1D4ED8", "alcohol"),
    "amine": Kind("#4D7C0F", "amine"),
    "double": Kind(GREY, "double bond"),
    "triple": Kind(GREY, "triple bond"),
    "ether": Kind(GREY, "ether"),
    "halogen": Kind(GREY, "halogen"),
    "salt": Kind("#BE123C", "acid without its proton"),
}
TWELVE = [k for k in KINDS if k != "salt"]


def record(name):
    """The molecule of a file in structures/."""
    return molecules.structure(f"structures/{name}.yaml")


def groups(mol):
    """The groups as (kind, atoms from 1). A phenol counts as an alcohol here, as in F4 Chapter 9."""
    sym = [a.symbol for a in mol.atoms]
    order = {}
    for b in mol.bonds:
        order[b.a, b.b] = order[b.b, b.a] = 1.5 if b.aromatic else b.order
    near = {i: [j for j in range(len(sym)) if (i, j) in order] for i in range(len(sym))}
    out, used = [], set()

    def add(kind, *atoms):
        out.append((kind, tuple(n + 1 for n in atoms)))
        used.update(atoms)

    for c in range(len(sym)):
        double = [o for o in near[c] if sym[c] == "C" and sym[o] == "O" and order[c, o] == 2]
        if not double:
            continue
        single = [x for x in near[c] if order[c, x] < 2 and sym[x] in "ON"]
        if not single:
            add("aldehyde" if mol.atoms[c].h else "ketone", c, double[0])
        elif sym[single[0]] == "N":
            add("amide", c, double[0], *single)
        elif mol.atoms[single[0]].charge:
            add("salt", c, double[0], single[0])
        else:
            add("acid" if mol.atoms[single[0]].h else "ester", c, double[0], single[0])
    for i in range(len(sym)):
        if i in used:
            continue
        if sym[i] == "O":
            add("alcohol" if mol.atoms[i].h else "ether", i)
        elif sym[i] == "N":
            triple = [c for c in near[i] if order[i, c] == 3]
            add("nitrile", triple[0], i) if triple else add("amine", i)
        elif sym[i] in ("F", "Cl", "Br", "I"):
            add("halogen", i)
    for b in mol.bonds:
        if sym[b.a] == sym[b.b] == "C" and not b.aromatic and b.order > 1:
            add("double" if b.order == 2 else "triple", b.a, b.b)
    return sorted(out, key=lambda g: (list(KINDS).index(g[0]), g[1]))


def has(mol, *kinds):
    """The groups that a figure speaks of are the groups of the record, no more and no fewer."""
    found = [k for k, _ in groups(mol)]
    assert sorted(found) == sorted(kinds), (mol.smiles, found)
    return mol


def hydrogens(mol):
    """All hydrogens of a record, also those that a skeleton does not show."""
    return sum(a.h + (a.symbol == "H") for a in mol.atoms)


def rings_and_doubles(mol):
    """The number from the formula: (2C + 2 + N - H - X)/2, for a molecule without a charge."""
    n = {s: sum(a.symbol == s for a in mol.atoms) for s in ("C", "N", "F", "Cl", "Br", "I")}
    twice = 2 * n["C"] + 2 + n["N"] - hydrogens(mol) - n["F"] - n["Cl"] - n["Br"] - n["I"]
    assert twice % 2 == 0
    return twice // 2


def centred(c, p, draw):
    """Draw with the middle of the box at p. draw(canvas, at) gives a Drawn."""
    b = draw(Canvas(), (0.0, 0.0)).box
    return draw(c, (p[0] - (b[0] + b[2]) / 2, p[1] - (b[1] + b[3]) / 2))


def skeleton(c, mol, p, bond=BOND, **kw):
    """The skeletal formula with its middle at p."""
    return centred(c, p, lambda cc, at: molecules.skeletal(cc, mol, at, bond, **kw))


def glow(c, d, atoms, colour, r=0.2, light=0.72):
    """A light band under some atoms of a drawing and under the bonds between them."""
    fill = tint(colour, light)
    for n in atoms:
        c.circle(d.atom(n), r, n=28, color=None, fill=fill, layer=FILL)
    for b in d.mol.bonds:
        m, n = b.a + 1, b.b + 1
        if m in atoms and n in atoms:
            p, q = d.atom(m), d.atom(n)
            v = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p)) * r
            c.path([p + v, q + v, q - v, p - v], color=None, closed=True, fill=fill, layer=FILL)


def light(c, d, kinds=None, r=0.2):
    """The bands under the groups of a drawing, or under the groups of some kinds only."""
    for kind, atoms in groups(d.mol):
        if kinds is None or kind in kinds:
            glow(c, d, atoms, KINDS[kind].colour, r)
    return d


def marked(c, mol, p, bond=BOND, kinds=None, r=0.2, **kw):
    """The skeleton with its middle at p and a band under each group."""
    return light(c, skeleton(c, mol, p, bond, **kw), kinds, r)


def dots(c, d, atoms, colour, r=0.095):
    """A dot on each of the atoms (numbers from 1) of a drawing."""
    for n in atoms:
        c.circle(d.atom(n), r, n=30, fill=colour if isinstance(colour, str) else colour[n], color="white", width=0.8)


def beside(d, n):
    """The direction (length 1) from atom n of a drawing in which there is most room between its bonds."""
    p = d.atom(n)
    ways = [d.atom((b.b if b.a == n - 1 else b.a) + 1) - p for b in d.mol.bonds if n - 1 in (b.a, b.b)]
    round_ = [np.array([np.cos(t), np.sin(t)]) for t in np.linspace(0, 2 * np.pi, 73)[:-1]]
    return min(round_, key=lambda u: (round(max(u @ w / np.hypot(*w) for w in ways), 3), u[1]))


def number(c, p, n, colour, r=0.21):
    """A white number on a disc: a step or a look."""
    c.circle(p, r, n=36, fill=colour, color=None)
    c.text(p, rf"\textbf{{{n}}}", color="white", size="footnotesize")


def spheres(c, xyz, symbols, p, scale=0.3, turn=0.0, tilt=0.0, colour=None, width=0.6):
    """The model with full balls: each atom as large as the room that it takes. The higher ball covers the lower one."""
    q = models.view(np.asarray(xyz, float), turn, tilt)
    mid = (q[:, :2].min(axis=0) + q[:, :2].max(axis=0)) / 2
    c.fixed = 1.0
    turns = np.linspace(0, 2 * np.pi, 61)[:-1]
    r = [TOUCH[s] for s in symbols]
    for i in np.argsort(q[:, 2]):
        edge = q[i, :2] + r[i] * np.column_stack([np.cos(turns), np.sin(turns)])
        for j in range(len(q)):
            d = q[j, :2] - q[i, :2]
            if j == i or abs(q[j, 2] - q[i, 2]) > 0.3 or np.hypot(*d) >= r[i] + r[j]:
                continue
            edge = _cut(edge, q[i, :2], d, (d @ d + r[i] ** 2 - r[j] ** 2) / 2)
        fill = colour or el.colour(symbols[i])
        c.polygon([tuple(np.asarray(p, float) + scale * (e - mid)) for e in edge], fill=fill, color="#1E293B", width=width)


def _cut(edge, origin, d, most):
    """The part of a polygon with (x - origin).d at most this value."""
    out = []
    for a, b in zip(edge, np.roll(edge, -1, axis=0), strict=True):
        u, v = (a - origin) @ d, (b - origin) @ d
        if u <= most:
            out.append(a)
        if (u <= most) != (v <= most):
            out.append(a + (b - a) * (most - u) / (v - u))
    return np.array(out)


def model(c, mol, p, scale=0.4, turn=0.0, tilt=0.0, kinds=None, r=0.95, **kw):
    """The model with balls and sticks with its middle at p, and a patch of colour behind each of its groups."""
    _full, xyz = models.mo.solid(mol)
    xyz = np.asarray(xyz, float)
    q = models.view(xyz, turn, tilt)[:, :2]
    at = np.asarray(p, float) - scale * (q.min(axis=0) + q.max(axis=0)) / 2
    for kind, atoms in groups(mol):
        if kinds is None or kind in kinds:
            for n in atoms:
                c.circle(models._place(xyz[n - 1], turn, tilt, at, scale)[0], r * scale, n=36, color=None, fill=tint(KINDS[kind].colour, 0.6), layer=FILL)
    models.molecule(c, mol, turn=turn, tilt=tilt, scale=scale, at=at, **kw)


def zigzag(p, n, bond=BOND, up=True):
    """The places of n atoms of a chain that starts at p, with 30 degrees between a bond and the horizontal."""
    return [(p[0] + k * bond * 0.8660254, p[1] + (k % 2) * (0.5 if up else -0.5) * bond) for k in range(n)]


def moved(mol, turn=0.0, flip=False, swing=()):
    """The same molecule in another drawing. swing holds bonds (a, b): the part behind b is laid to the other side of the
    line a-b, as a turn about this single bond does. Then the paper is turned, and flip looks at it from behind."""
    xy = np.asarray(mol.xy, float)
    near = {i: [] for i in range(len(xy))}
    for b in mol.bonds:
        near[b.a].append(b.b)
        near[b.b].append(b.a)
    for a, b in swing:
        a, b = a - 1, b - 1
        part, new = {b}, [b]
        while new:
            new = [j for i in new for j in near[i] if j not in part and j != a]
            part.update(new)
        assert a not in part
        u = (xy[b] - xy[a]) / np.hypot(*(xy[b] - xy[a]))
        for i in part:
            v = xy[i] - xy[a]
            xy[i] = xy[a] + 2 * (v @ u) * u - v
    t = np.radians(turn)
    xy = xy @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
    if flip:
        xy = xy * (-1, 1)
    return replace(mol, xy=[tuple(p) for p in xy])


def _ray(p, deg, bond=BOND):
    """The place one bond away from p in a direction."""
    return (p[0] + bond * np.cos(np.radians(deg)), p[1] + bond * np.sin(np.radians(deg)))


def _bonds(c, at, pairs, off=0.09):
    """Lines by hand: (a, b) for one line, (a, b, 2, 0) for two equal lines."""
    for a, b, *more in pairs:
        p, q = np.asarray(at[a], float), np.asarray(at[b], float)
        v = np.array([-(q - p)[1], (q - p)[0]]) / np.hypot(*(q - p))
        for s in (-1, 1) if more else (0,):
            c.segment(p + s * off * 0.55 * v, q + s * off * 0.55 * v, width=molecules.LINE)


def card(c, kind, p):
    """A small drawing by hand, about the point p: R is the rest of the molecule."""
    b = 0.72
    x, y = p
    rest = {"color": "mutedtext"}
    if kind in ("acid", "ester", "amide", "aldehyde", "ketone"):
        mid = (x - (0.3 if kind == "ester" else 0), y - 0.12)
        o, left, right = _ray(mid, 90, 0.62), _ray(mid, 210, b), _ray(mid, -30, b)
        _bonds(c, (mid, _step(mid, o, 0.4), _step(mid, left, 0.52), _step(mid, right, 0.5)), ((0, 1, 2, 0), (0, 2), (0, 3)))
        c.text(o, "O")
        c.text((left[0] - 0.02, left[1]), "R", **rest)
        far = {"acid": "OH", "ester": "O", "amide": "$\\mathrm{NH_2}$", "aldehyde": "H", "ketone": "R"}[kind]
        c.text((right[0] + (0.12 if kind in ("acid", "amide") else 0.0), right[1]), far, color="mutedtext" if far == "R" else "ink")
        if kind == "ester":
            end = _ray(right, 30, b)
            c.segment(_step(right, end, 0.18), _step(right, end, 0.52), width=0.8)
            c.text(end, "R", **rest)
        return
    if kind in ("double", "triple"):
        a, e = (x - 0.36, y), (x + 0.36, y)
        if kind == "double":
            _bonds(c, (a, e), ((0, 1, 2, 0),))
            for q, degs in ((a, (120, 240)), (e, (60, -60))):
                for t in degs:
                    c.segment(q, _step(q, _ray(q, t, 0.62), 0.3), width=0.8)
                    c.text(_ray(q, t, 0.48), "R" if t in (240, 60) else "H", color="mutedtext")
        else:
            for s in (-0.08, 0, 0.08):
                c.segment((a[0], y + s), (e[0], y + s), width=0.8)
            c.segment(a, (a[0] - 0.45, y), width=0.8)
            c.segment(e, (e[0] + 0.45, y), width=0.8)
            c.text((a[0] - 0.62, y), "R", **rest)
            c.text((e[0] + 0.62, y), "H", **rest)
        return
    if kind == "nitrile":
        c.text((x - 0.95, y), "R", **rest)
        c.segment((x - 0.78, y), (x - 0.2, y), width=0.8)
        for s in (-0.08, 0, 0.08):
            c.segment((x - 0.2, y + s), (x + 0.35, y + s), width=0.8)
        c.text((x + 0.53, y), "N")
        return
    if kind == "ether":
        left, right = _ray(p, 210, b), _ray(p, -30, b)
        for q in (left, right):
            c.segment(_step(p, q, 0.18), _step(p, q, 0.52), width=0.8)
            c.text(q, "R", **rest)
        c.text(p, "O")
        return
    c.text((x - 0.6, y), "R", **rest)
    c.segment((x - 0.43, y), (x + 0.1, y), width=0.8)
    c.text((x + 0.42, y), {"alcohol": "OH", "amine": "$\\mathrm{NH_2}$", "halogen": "Cl"}[kind])


def _step(p, q, d):
    """The point at the distance d from p on the way to q."""
    n = ((q[0] - p[0]) ** 2 + (q[1] - p[1]) ** 2) ** 0.5
    return (p[0] + d * (q[0] - p[0]) / n, p[1] + d * (q[1] - p[1]) / n)


class Graph:
    """Axes in centimetres on the canvas. at(x, y) is the place of a pair of numbers; log takes powers of ten for y."""

    def __init__(self, c, x0, y0, w, h, xr, yr, log=False):
        self.c, self.x0, self.y0, self.w, self.h, self.xr, self.yr, self.log = c, x0, y0, w, h, xr, yr, log
        c.segment((x0, y0), (x0 + w, y0), color="ink", width=0.7)
        c.segment((x0, y0), (x0, y0 + h), color="ink", width=0.7)

    def at(self, x, y):
        lo, hi = self.yr
        t = (np.log10(y / lo) / np.log10(hi / lo)) if self.log else (y - lo) / (hi - lo)
        return (self.x0 + self.w * (x - self.xr[0]) / (self.xr[1] - self.xr[0]), self.y0 + self.h * t)

    def ticks(self, xs=(), ys=(), xname="", yname="", grid=True, names=None):
        """Marks and numbers on both axes. names holds other words for the marks of x."""
        for k, x in enumerate(xs):
            p = self.at(x, self.yr[0])
            self.c.segment(p, (p[0], p[1] - 0.08), color="ink", width=0.6)
            self.c.text((p[0], p[1] - 0.3), names[k] if names else f"{x:g}", size="small")
        for y in ys:
            p = self.at(self.xr[0], y)
            if grid:
                self.c.segment(p, (p[0] + self.w, p[1]), color="light", width=0.5)
            self.c.text((p[0] - 0.08, p[1]), f"${y:g}$", pos="left", size="small", gap=1)
        if xname:
            self.c.text((self.x0 + self.w / 2, self.y0 - 0.78), STRUT + xname)
        if yname:
            self.c.text((self.x0 - 0.1, self.y0 + self.h + 0.32), STRUT + yname, pos="right", gap=0)
        return self

    def line(self, pairs, colour, width=1.1, dash="solid"):
        self.c.path([self.at(*p) for p in pairs], color=colour, width=width, dash=dash)

    def dots(self, pairs, colour, r=0.085, open_=False):
        for p in pairs:
            self.c.circle(self.at(*p), r, n=28, fill="white" if open_ else colour, color=colour if open_ else "white", width=1.0 if open_ else 0.5)


def table_of(path):
    """The rows of a table in data/O1 as dictionaries."""
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def boiling():
    """{family: {carbons: °C}} from data/O1/families-nist."""
    out = {}
    for row in table_of("data/O1/families-nist/extract/boiling.csv"):
        out.setdefault(row["family"], {})[int(row["carbons"])] = float(row["kelvin"]) - 273.15
    return out


__all__ = [
    "BOND",
    "FAMILY",
    "GREY",
    "KINDS",
    "RIGHT",
    "STRUT",
    "TWELVE",
    "WRONG",
    "Graph",
    "beside",
    "boiling",
    "box",
    "card",
    "centred",
    "cross",
    "dots",
    "glow",
    "groups",
    "has",
    "hook",
    "hydrogens",
    "light",
    "link",
    "marked",
    "model",
    "moved",
    "number",
    "page",
    "put",
    "record",
    "rings_and_doubles",
    "skeleton",
    "spheres",
    "table_of",
    "tint",
    "zigzag",
]
