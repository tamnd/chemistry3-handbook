"""Shared by the figures of F5, Chapter 11: a line of SMILES as two lists, and the two lists as points and lines.

The drawings do not take their numbers from the Go program. `read` reads a line in Python with one pattern for all signs, and
`rings` counts with sets that grow together and not with a walk, so that a picture and a listing are two ways to the same
answer. `layout` lays the atoms of a line on the places of a record in structures/. Atoms count from 1. One unit of the
canvas is one centimetre.
"""

import re

import numpy as np
from _f5 import BAD, CHOSEN, GOOD, LOST, RAW, STRUT, page, tint
from _f5_01 import FINE, PAPER, PITCH, card, code, cross, lines, row, strip, tick, tt

from chb.figlib import FILL, MARK
from chb.figlib import elements as el

SIGN = re.compile(r"(?P<atom>Cl|Br|[CNOSPFIcnos])|(?P<open>\()|(?P<close>\))|(?P<bond>[=#])|(?P<ring>[1-9])|(?P<dot>\.)")
HANDS = {"C": (4,), "N": (3,), "O": (2,), "S": (2, 4, 6), "P": (3, 5), "F": (1,), "Cl": (1,), "Br": (1,), "I": (1,)}
CHOLESTEROL = "CC(C)CCCC(C)C1CCC2C1(CCC3C2CC=C4C3(CCC(C4)O)C)C"
MENTHOL = "CC(C)C1CCC(C)CC1O"
CAFFEINE = "Cn1cnc2c1c(=O)n(C)c(=O)n2C"
SUCROSE = "OCC1OC(CO)(OC2OC(CO)C(O)C(O)C2O)C(O)C1O"
NAPHTHALENE = "c1ccc2ccccc2c1"


class Graph:
    """atoms are the letters, bonds are (a, b, order) with a and b from 1, h are the hydrogens that nobody wrote."""

    def __init__(self, line):
        self.line, self.atoms, self.bonds, self.small, self.steps = line, [], [], [], []
        last, order, pile, waits, at = 0, 1, [], {}, 0
        for m in SIGN.finditer(line):
            assert m.start() == at, (line, at)
            at, kind, sign = m.end(), m.lastgroup, m.group()
            if kind == "atom":
                self.atoms.append(sign.capitalize())
                self.small.append(sign.islower())
                if last:
                    self.bonds.append((last, len(self.atoms), order))
                last, order = len(self.atoms), 1
            elif kind == "open":
                pile.append(last)
            elif kind == "close":
                last = pile.pop()
            elif kind == "bond":
                order = {"=": 2, "#": 3}[sign]
            elif kind == "dot":
                last = 0
            elif sign in waits:
                a, o = waits.pop(sign)
                self.bonds.append((a, last, max(o, order)))
                order = 1
            else:
                waits[sign], order = (last, order), 1
            self.steps.append((sign, m.start(), len(self.atoms), len(self.bonds), last, list(pile), {k: v[0] for k, v in waits.items()}))
        assert at == len(line) and not pile and not waits, line
        self.h = []
        for k, (s, small) in enumerate(zip(self.atoms, self.small, strict=True), 1):
            used = sum(o for a, b, o in self.bonds if k in (a, b))
            free = min(n for n in HANDS[s] if n >= used) - used
            self.h.append(max(free - small, 0))

    def near(self, k):
        return [b if a == k else a for a, b, _ in self.bonds if k in (a, b)]

    def formula(self):
        count = {}
        for s in self.atoms:
            count[s] = count.get(s, 0) + 1
        count["H"] = sum(self.h)
        names = [s for s in ("C", "H") if count.get(s)] + sorted(s for s in count if s not in "CH" and count[s])
        return "".join(s + (str(count[s]) if count[s] > 1 else "") for s in names)

    def rings(self, leave=None):
        """Each bond joins two sets of atoms, or closes a ring inside one."""
        home, closed = list(range(len(self.atoms) + 1)), []
        for k, (a, b, _) in enumerate(self.bonds):
            if k == leave:
                continue
            x, y = home[a], home[b]
            if x == y:
                closed.append(k)
            home = [x if v == y else v for v in home]
        return closed

    def pieces(self, leave=None):
        return len(self.atoms) - len(self.bonds) + (leave is not None) + len(self.rings(leave))

    def in_ring(self):
        return [k for k in range(len(self.bonds)) if self.pieces(k) == self.pieces()]

    def rounds(self, n):
        """The numbers after 0, 1, ... n rounds: first the neighbours, then the sum of the numbers of the neighbours."""
        out = [[len(self.near(k)) for k in range(1, len(self.atoms) + 1)]]
        for _ in range(n):
            out.append([sum(out[-1][j - 1] for j in self.near(k)) for k in range(1, len(self.atoms) + 1)])
        return out


def layout(graph, mol):
    """The places of the record for the atoms of the line. The two graphs are laid on each other atom by atom."""
    other = {i: set() for i in range(len(mol.atoms))}
    for b in mol.bonds:
        other[b.a].add(b.b)
        other[b.b].add(b.a)
    near = [set(graph.near(k)) for k in range(1, len(graph.atoms) + 1)]

    def go(k, found):
        if k == len(near):
            return found
        for i in other:
            if i in found or mol.atoms[i].symbol != graph.atoms[k] or len(other[i]) != len(near[k]):
                continue
            if all((found[j - 1] in other[i]) for j in near[k] if j <= k) and \
                    sum(x in other[i] for x in found) == sum(j <= k for j in near[k]):
                done = go(k + 1, [*found, i])
                if done:
                    return done
        return None

    found = go(0, [])
    assert found and len(near) == len(mol.atoms), graph.line
    return [np.asarray(mol.xy[i][:2], float) for i in found]


def put(places, at, scale, turn=0.0, flip=False):
    """Places with the middle of their box at `at`."""
    q = np.asarray(places, float) * ((-1, 1) if flip else (1, 1))
    t = np.radians(turn)
    q = q @ np.array([[np.cos(t), np.sin(t)], [-np.sin(t), np.cos(t)]])
    mid = (q.min(axis=0) + q.max(axis=0)) / 2
    return [np.asarray(at, float) + scale * (p - mid) for p in q]


def link(c, p, q, order=1, color=RAW, width=1.6, dash="solid", off=0.055, layer=None):
    p, q = np.asarray(p, float), np.asarray(q, float)
    u = (q - p) / np.hypot(*(q - p))
    v = off * np.array([-u[1], u[0]])
    for s in {1: (0,), 2: (-1, 1), 3: (-1.7, 0, 1.7)}[order]:
        c.segment(p + s * v, q + s * v, color=color, width=width, dash=dash)


def net(c, graph, at, r=0.2, atoms=None, bonds=None, colours=None, widths=None, dashes=None, inks=None, numbers=None, letters=True,
        single=False, size="", fills=None):
    """The graph as discs and lines. `atoms` and `bonds` say how many of each are there already. `colours`, `widths` and
    `dashes` belong to bonds (from 0), `inks` and `fills` to atoms (from 1). `numbers` maps an atom to words beside it, with
    the angle of the place, as (words, angle) or (words, angle, colour)."""
    n = len(graph.atoms) if atoms is None else atoms
    for k, (a, b, o) in enumerate(graph.bonds if bonds is None else graph.bonds[:bonds]):
        if max(a, b) <= n:
            link(c, at[a - 1], at[b - 1], 1 if single else o, color=(colours or {}).get(k, RAW), width=(widths or {}).get(k, 1.6),
                 dash=(dashes or {}).get(k, "solid"))
    for k in range(1, n + 1):
        s = graph.atoms[k - 1]
        edge = (inks or {}).get(k, "ink")
        c.circle(at[k - 1], r, n=40, fill=(fills or {}).get(k, "white"), color=edge, width=1.6 if k in (inks or {}) else 1.0)
        if letters:
            c.label(at[k - 1], rf"\mathrm{{{s}}}", pos="center", size=size, color=el.word_colour(s))
    for k, (words, angle, *colour) in (numbers or {}).items():
        if k <= n:
            t = np.radians(angle)
            c.text(np.asarray(at[k - 1]) + (r + (0.17 if len(words) < 2 else 0.26)) * np.array([np.cos(t), np.sin(t)]), words, size=FINE, color=colour[0] if colour else CHOSEN)


def ring(n, at, r, start=90.0, way=-1):
    """The places of a ring with n corners. The first one stands at the angle `start`, and the way is that of a clock."""
    return [np.asarray(at, float) + r * np.array([np.cos(t), np.sin(t)]) for t in (np.radians(start + way * 360 * k / n) for k in range(n))]


def beside(p, angle, length):
    t = np.radians(angle)
    return np.asarray(p, float) + length * np.array([np.cos(t), np.sin(t)])


def bare(c, graph, at, colours=None, widths=None, letters=(), size="", off=0.07):
    """The graph as a line drawing: a corner is a carbon, and each other atom has its letters with its hydrogens."""
    shown = {k: s for k, s in enumerate(graph.atoms, 1) if s != "C" or k in letters}
    for k, (a, b, o) in enumerate(graph.bonds):
        p, q = np.asarray(at[a - 1], float), np.asarray(at[b - 1], float)
        u = (q - p) / np.hypot(*(q - p))
        link(c, p + (0.24 * u if a in shown else 0), q - (0.24 * u if b in shown else 0), o, color=(colours or {}).get(k, "ink"), width=(widths or {}).get(k, 1.5), off=off)
    for k, s in shown.items():
        h = graph.h[k - 1]
        tail = "" if not h else r"\mathrm{H}" if h == 1 else rf"\mathrm{{H_{h}}}"
        left = all(at[j - 1][0] > at[k - 1][0] + 0.05 for j in graph.near(k)) and h
        x, y = at[k - 1]
        c.label((x + 0.15, y) if left else (x - 0.15, y), tail + rf"\mathrm{{{s}}}" if left else rf"\mathrm{{{s}}}" + tail, pos="left" if left else "right", gap=0, size=size,
                color=el.word_colour(s))


def outward(graph, at, k):
    """The widest gap between the bonds of an atom, as an angle in degrees."""
    used = sorted(np.degrees(np.arctan2(*(at[j - 1] - at[k - 1])[::-1])) % 360 for j in graph.near(k))
    if not used:
        return 90.0
    gaps = [((used[(i + 1) % len(used)] - a) % 360 or 360, a) for i, a in enumerate(used)]
    wide, a = max(gaps, key=lambda g: (round(g[0], 3), -g[1]))
    return a + wide / 2


def tags(graph, at, words=None, color=CHOSEN):
    """A number beside each atom, in the widest gap."""
    return {k: (str(k if words is None else words[k - 1]), outward(graph, at, k), color) for k in range(1, len(graph.atoms) + 1)}


def pairs(graph):
    return [tuple(sorted((a, b))) for a, b, _ in graph.bonds]


for _line, _formula, _n, _m, _r in ((CHOLESTEROL, "C27H46O", 28, 31, 4), (MENTHOL, "C10H20O", 11, 11, 1), (CAFFEINE, "C8H10N4O2", 14, 15, 2),
                                    (SUCROSE, "C12H22O11", 23, 24, 2), (NAPHTHALENE, "C10H8", 10, 11, 2)):
    _g = Graph(_line)
    assert (_g.formula(), len(_g.atoms), len(_g.bonds), len(_g.rings())) == (_formula, _n, _m, _r), _line

__all__ = [
    "BAD",
    "CAFFEINE",
    "CHOLESTEROL",
    "CHOSEN",
    "FILL",
    "FINE",
    "GOOD",
    "LOST",
    "MARK",
    "MENTHOL",
    "NAPHTHALENE",
    "PAPER",
    "PITCH",
    "RAW",
    "STRUT",
    "SUCROSE",
    "Graph",
    "bare",
    "beside",
    "card",
    "code",
    "cross",
    "layout",
    "lines",
    "link",
    "net",
    "outward",
    "page",
    "pairs",
    "put",
    "ring",
    "row",
    "strip",
    "tags",
    "tick",
    "tint",
    "tt",
]
