"""Helpers of A2, Chapter 6: the measured lists and curves of the chapter, the drawing of a molecule with a letter and a colour
for each kind of carbon atom, a benzene ring with groups on its corners and the count of its kinds.

A kind has a letter in a small disc, so a figure reads in grey too. The colours of the kinds are not those of the four witnesses.
"""

import csv
import math
from collections import defaultdict
from dataclasses import replace
from pathlib import Path

import numpy as np
from _a2 import CARBON, GREY, STRUT, tint
from _a2_spectra import Sheet

from chb import molecule as mo
from chb.figlib import models, molecules
from chb.figlib.geom import fmt
from chb.figlib.tikz import MARK

DATA = Path(__file__).resolve().parents[2] / "data/A2"
KINDS = ("#4D7C0F", "#C2410C", "#7C3AED", "#0369A1", "#A16207", "#BE185D", "#44403C", "#047857", "#4338CA", "#9F1239")
LETTERS = "abcdefghij"
AXIS = "shift of the carbon in ppm"
TICKS = (200, 150, 100, 50, 0)

# the seven lines of the two files of the opening
FILE1 = (193.1, 143.9, 141.6, 130.6, 130.1, 21.6, 20.6)
FILE2 = (192.1, 156.4, 134.7, 130.1, 127.3, 34.6, 23.8)
PARA, META, ORTHO = (134.70, 128.92, 20.98), (137.79, 129.91, 128.16, 126.03, 21.35), (136.51, 129.58, 125.78, 19.75)
# linalool: shift, height in the list, hydrogen atoms on the carbon
LINALOOL = ((145.00, 4.04, 1), (132.01, 2.01, 0), (124.28, 3.98, 1), (111.70, 4.98, 2), (73.51, 2.93, 0), (42.00, 4.06, 2),
            (27.89, 4.49, 3), (25.72, 4.54, 3), (22.79, 4.57, 2), (17.71, 4.28, 3))


def rows(name):
    """The rows of a table of the data folder, as dictionaries."""
    with open(DATA / name, newline="") as f:
        return list(csv.DictReader(f))


def curve(name):
    """The shifts and the heights of a measured curve."""
    r = rows(f"bmrb-carbons/extract/trace-{name}.csv")
    return np.array([float(q["shift_ppm"]) for q in r]), np.array([float(q["height"]) for q in r])


_cases = defaultdict(list)
for _q in rows("chemotion-cases/extract/carbon-lines.csv"):
    _cases[_q["substance"]].append((float(_q["shift_ppm"]), int(_q["atoms"])))
assert tuple(s for s, _ in _cases["2,4,6-trimethylbenzaldehyde"]) == FILE1 and sum(n for _, n in _cases["2,4,6-trimethylbenzaldehyde"]) == 10
assert tuple(s for s, _ in _cases["4-propan-2-ylbenzaldehyde"]) == FILE2 and sum(n for _, n in _cases["4-propan-2-ylbenzaldehyde"]) == 10
_list = [(float(q["shift_ppm"]), float(q["height"])) for q in rows("bmrb-carbons/extract/lines.csv") if q["record"] == "bmse001138" and q["experiment"] == "1D 13C"]
assert len(_list) == 10 and all(abs(a - s) < 0.006 and h == g for (s, h), (a, g, _) in zip(_list, LINALOOL, strict=True))
assert sum(n for _, _, n in LINALOOL) == 17


def words(c, x, y, text, colour="ink", pos="center", **kw):
    """One line of words; a text that starts with $ is math."""
    c.text((x, y), text if text.startswith("$") else STRUT + text, color=colour, pos=pos, **kw)


def lines(c, x, y, texts, colour="ink", pos="center", step=0.42):
    """Lines of words, the first one at y."""
    for k, t in enumerate(texts):
        words(c, x, y - step * k, t, colour, pos)


def even(c, box, shifts, height=0.8, colour=CARBON, names=None, ticks=TICKS, axis=AXIS, left=220, right=0, width=1.4, **kw):
    """The lines of a list without heights, all drawn alike. names gives words above each line."""
    s = Sheet(c, box, left, right, "carbon", ticks, axis, CARBON, **kw)
    for k, at in enumerate(shifts):
        s.bar(at, height, colour, width)
        if names:
            s.name(at, height, names[k])
    return s


def spread(xs, gap):
    """Places near the numbers xs in the same order, with at least gap between neighbours."""
    order = sorted(range(len(xs)), key=lambda k: xs[k])
    groups = []                                         # clusters of neighbours: [first, last, middle]
    for n, k in enumerate(order):
        groups.append([n, n, xs[k]])
        while len(groups) > 1:
            (a, b, m), (d, e, q) = groups[-2:]
            if q - (e - d) * gap / 2 - (m + (b - a) * gap / 2) >= gap - 1e-9:
                break
            na, nb = b - a + 1, e - d + 1
            groups[-2:] = [[a, e, (na * m + nb * q) / (na + nb)]]
    out = [0.0] * len(xs)
    for a, b, m in groups:
        for n in range(a, b + 1):
            out[order[n]] = m + (n - (a + b) / 2) * gap
    return out


def tags(s, shifts, height, texts, up=0.6, gap=0.98, colour="ink"):
    """Words above the lines of a sheet, in one row. Where lines stand close together the words move apart, and a thin line leads to each."""
    for v, x, w in zip(shifts, spread([s.x(v) for v in shifts], gap), texts, strict=True):
        s.c.path([(s.x(v), s.y(height) + 0.05), (x, s.y(height) + up - 0.2)], color="muted", width=0.4)
        s.c.text((x, s.y(height) + up), STRUT + w, color=colour)


def hsign(c, x, y, n, r=0.15, colour="ink"):
    """The sign for the hydrogen atoms on a carbon: a cross for 0, a filled circle for 1, a triangle downward for 2, a ring for 3."""
    if n == 0:
        c.segment((x - r, y - r), (x + r, y + r), color=colour, width=1.6)
        c.segment((x - r, y + r), (x + r, y - r), color=colour, width=1.6)
    elif n == 2:
        c.polygon([(x - 1.15 * r, y + 0.8 * r), (x + 1.15 * r, y + 0.8 * r), (x, y - 1.1 * r)], color=colour, fill=colour, width=0.6)
    else:
        c.circle((x, y), r, color=colour, fill=colour if n == 1 else "white", width=1.4)


class Graph:
    """Two axes in centimetres: box is (x0, x1, y0, y1), and xs and ys are the pairs of values at the ends of the axes."""

    def __init__(self, c, box, xs, ys, xticks=(), yticks=(), xname="", yname=""):
        self.c, self.box, self.xs, self.ys = c, box, xs, ys
        x0, x1, y0, y1 = box
        c.path([(x0, y1), (x0, y0), (x1, y0)], width=0.6)
        for t in xticks:
            c.tick((self.x(t), y0), (0, 1), length=5)
            c.label((self.x(t), y0), fmt(t), pos="below", size="footnotesize", gap=3.4, tick=True)
        for t in yticks:
            c.tick((x0, self.y(t)), (1, 0), length=5)
            c.label((x0, self.y(t)), fmt(t), pos="left", size="footnotesize", gap=3.4, tick=True)
        if xname:
            c.text(((x0 + x1) / 2, y0 - 0.95), STRUT + xname)
        if yname:
            c.text((x0 - 0.1, y1 + 0.3), STRUT + yname, pos="right", gap=0)

    def x(self, v):
        return self.box[0] + (v - self.xs[0]) / (self.xs[1] - self.xs[0]) * (self.box[1] - self.box[0])

    def y(self, v):
        return self.box[2] + (v - self.ys[0]) / (self.ys[1] - self.ys[0]) * (self.box[3] - self.box[2])

    def at(self, a, b):
        return self.x(a), self.y(b)


def trace(c, box, name, tall, left=220, right=-3, cut=1.0, grey=(), scale=1.0, ticks=TICKS, axis=AXIS, base=0.0, **kw):
    """A measured curve in the box. tall is the height in the data that reaches the top of the box, and what is higher is cut off.
    grey are pairs (shift, shift) with the parts that do not belong to the sample. base is the place of the zero in the box."""
    s = Sheet(c, box, left, right, "carbon", ticks, axis, CARBON, **kw)
    x, y = curve(name)
    y = np.clip(y * scale / tall, -base, cut)
    keep = (x <= left) & (x >= right)
    x, y = x[keep], y[keep]
    odd = np.zeros(len(x), bool)
    for a, b in grey:
        odd |= (x <= max(a, b)) & (x >= min(a, b))
    start = 0
    for k in range(1, len(x) + 1):                      # one path for each run of points of one colour
        if k == len(x) or odd[k] != odd[start]:
            j = slice(max(start - 1, 0), k)
            c.path([(s.x(a), box[2] + (base + b) * (box[3] - box[2])) for a, b in zip(x[j], y[j], strict=True)],
                   color=GREY if odd[start] else CARBON, width=0.9)
            start = k
    return s


def carbon_kinds(mol):
    """The kinds of carbon atoms as lists of atom numbers from 0: the neighbours are compared until nothing changes. Two groups on
    one carbon that no mirror joins (camphor, linalool, 3-methylbutan-2-ol) come out as one kind here, so do not ask it for them."""
    near = defaultdict(list)
    for b in mol.bonds:
        near[b.a].append((b.order, b.b))
        near[b.b].append((b.order, b.a))
    inring = {i for i in range(len(mol.atoms)) if _ring(near, i)}
    order = lambda o, i, j: 1.5 if i in inring and j in inring and len(near[i]) > 1 and _flat(near, i) and _flat(near, j) else o
    say = {i: (a.symbol, a.h) for i, a in enumerate(mol.atoms)}
    for _ in mol.atoms:
        say = {i: hash((say[i], tuple(sorted((order(o, i, j), say[j]) for o, j in near[i])))) for i in say}
    out = defaultdict(list)
    for i, a in enumerate(mol.atoms):
        if a.symbol == "C":
            out[say[i]].append(i)
    return sorted(out.values())


def _ring(near, i):
    """Does the atom i sit in a ring? It does if a neighbour is reached again without the bond between them."""
    for _, start in near[i]:
        seen, todo = {i}, [start]
        while todo:
            j = todo.pop()
            if j in seen:
                continue
            seen.add(j)
            for _, k in near[j]:
                if k == i and j != start:
                    return True
                todo.append(k)
    return False


def _flat(near, i):
    return any(o != 1 for o, _ in near[i])


def turned(name, turn=0.0, flip=False):
    """The molecule of a record with its flat drawing turned by an angle in degrees, and flipped before if you like."""
    mol = molecules.structure(f"structures/{name}.yaml")
    a = math.radians(turn)
    f = -1 if flip else 1
    return replace(mol, xy=[(f * x * math.cos(a) - y * math.sin(a), f * x * math.sin(a) + y * math.cos(a)) for x, y in mol.xy])


def draw(c, name, x, y, bond=0.62, turn=0.0, flip=False, **kw):
    """The skeletal formula of a record with the middle of its atoms at (x, y)."""
    mol = turned(name, turn, flip)
    xy = np.asarray(mol.xy, float)
    mid = (xy.min(axis=0) + xy.max(axis=0)) / 2
    return molecules.skeletal(c, mol, at=tuple(np.array([x, y]) + bond * (xy[0] - mid)), bond=bond, **kw)


def disc(c, x, y, k, r=0.19):
    """The mark of the kind number k (from 0): a disc in its colour with its letter."""
    c.circle((x, y), r, color=KINDS[k], fill=tint(KINDS[k], 0.78), width=1.0, layer=MARK)
    c.text((x, y), rf"\strut {LETTERS[k]}", color=KINDS[k], box=(0.2, 0.25))


def mark(c, drawn, kinds, r=0.19):
    """A disc on each carbon atom, with the letter of its kind. kinds are lists of atom numbers from 0 in the order of the letters."""
    for k, atoms in enumerate(kinds):
        for i in atoms:
            disc(c, *drawn.at[i], k, r)


def balls(c, name, x, y, scale, turn, tilt, letters=True):
    """A record as balls and sticks in space, with the letter of its kind on each ball of carbon and small white balls of hydrogen.
    Gives the number of kinds of carbon."""
    full, places = mo.solid(turned(name))
    p = np.asarray(places, float)
    p = p - (p.max(axis=0) + p.min(axis=0)) / 2
    p = np.array([models.view(q, turn, tilt) for q in p])
    kinds = carbon_kinds(turned(name))
    of = {i: k for k, atoms in enumerate(kinds) for i in atoms}
    parts = []
    for b in full.bonds:
        u, v = p[b.a], p[b.b]
        parts.append((min(u[2], v[2]) - 0.01, "bond", u, v))
    for i, a in enumerate(full.atoms):
        parts.append((p[i][2], "ball", a.symbol, i))
    at = lambda q: (x + scale * q[0], y + scale * q[1])
    for _, sort, a, b in sorted(parts, key=lambda q: q[0]):
        if sort == "bond":
            c.segment(at(a), at(b), color="ink", width=3.4)
            c.segment(at(a), at(b), color="white", width=2.0)
        elif a == "C":
            c.circle(at(p[b]), 0.2, color=KINDS[of[b]], fill=tint(KINDS[of[b]], 0.7), width=1.0)
            c.text(at(p[b]), rf"\strut {LETTERS[of[b]]}", color=KINDS[of[b]], box=(0.2, 0.25))
        else:
            c.circle(at(p[b]), 0.1, color=GREY, fill="white", width=0.8)
    return len(kinds)


# ------------------------------------------------------------------------------------------ rings
def corner(x, y, r, k):
    """The corner k (from 0, clockwise from the top) of a ring."""
    a = math.radians(90 - 60 * k)
    return x + r * math.cos(a), y + r * math.sin(a)


def ring_kinds(groups):
    """The kinds of the six corners of a ring with a group (a letter or "") on each corner, as lists of corners: all turns and
    mirrors of the hexagon that leave the groups unchanged join their corners."""
    moves = [[(s * k + t) % 6 for k in range(6)] for s in (1, -1) for t in range(6)]
    moves = [m for m in moves if all(groups[m[k]] == groups[k] for k in range(6))]
    return sorted({tuple(sorted({m[k] for m in moves})) for k in range(6)})


def ring(c, x, y, r, groups=("",) * 6, marks=True, stick=0.42, colours=None, rdisc=0.19):
    """A benzene ring with groups on its corners, and with a disc for the kind of each corner. Gives the kinds."""
    p = [corner(x, y, r, k) for k in range(6)]
    c.path(p, closed=True, width=1.0)
    for k in (0, 2, 4):
        q = [corner(x, y, r - 0.13, j) for j in (k, k + 1)]
        a, b = np.array(q)
        c.segment(a + 0.1 * (b - a), b - 0.1 * (b - a), width=1.0)
    for k, g in enumerate(groups):
        if g:
            c.segment(p[k], corner(x, y, r + stick, k), width=1.0)
            hx, hy = corner(x, y, r + stick + 0.17, k)
            c.text((hx, hy), STRUT + g, color=(colours or {}).get(g, "ink"), box=(0.25, 0.3))
    kinds = ring_kinds(groups)
    if marks:
        for n, ks in enumerate(kinds):
            for k in ks:
                disc(c, *p[k], n, rdisc)
    return kinds


assert [len(ring_kinds(g)) for g in (("R", "R", "", "", "", ""), ("R", "", "R", "", "", ""), ("R", "", "", "R", "", ""), ("R", "S", "", "", "", ""),
        ("R", "", "S", "", "", ""), ("R", "", "", "S", "", ""), ("R", "", "", "", "", ""), ("",) * 6)] == [3, 4, 2, 6, 6, 4, 4, 1]

__all__ = ["AXIS", "DATA", "FILE1", "FILE2", "Graph", "KINDS", "LETTERS", "LINALOOL", "META", "ORTHO", "PARA", "TICKS", "balls", "carbon_kinds", "corner", "curve", "disc",
           "draw", "even", "hsign", "lines", "mark", "ring", "ring_kinds", "rows", "spread", "tags", "trace", "turned", "words"]
