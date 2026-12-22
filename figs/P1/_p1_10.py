"""Shared by the figures of P1, Chapter 10: a drawer for dots and lines that counts the electrons itself.

A record in structures/ is a molecule that exists, and chb refuses a wrong count there. This chapter also needs drawings
with a fault, half finished drawings and electrons as coins. So `Dots` takes any drawing, and it computes the number of
electrons and each formal charge. The figure programs assert what the text says about them.
"""

from dataclasses import dataclass, field

import numpy as np

from chb.figlib import elements as el
from chb.figlib import molecules as m
from chb.figlib import tint
from chb.figlib.tikz import FILL, PT

MARK = "#0F6868"                              # a line or a word that is not a thing
BAD = "#B3471B"                               # a fault in a drawing
OUTER = {"H": 1, "Be": 2, "B": 3, "C": 4, "Si": 4, "N": 5, "P": 5, "O": 6, "S": 6, "F": 7, "Cl": 7, "Br": 7, "I": 7, "Xe": 8}
ROOM = {"H": 2}                               # all others here: eight

# Bond lengths in pm, single values of CCCBDB (refs/nistgeometry2022), and O-O in H2O2 of refs/herberth2021
LENGTH = {"C2H6": 153.6, "C6H6": 139.7, "C2H4": 133.9, "C2H2": 120.3, "O2": 120.8, "O3": 127.8, "H2O2": 145.2}


@dataclass
class Dots:
    """A drawing: atoms (symbol, x, y) in bond lengths, bonds {(i, j): pairs}, lone electrons of each atom."""
    atoms: list
    bonds: dict = field(default_factory=dict)
    lone: list = None

    def __post_init__(self):
        self.lone = list(self.lone or [0] * len(self.atoms))
        assert len(self.lone) == len(self.atoms)

    def order(self, i):
        return sum(n for ij, n in self.bonds.items() if i in ij)

    def charge(self, i):
        """The formal charge v - l - b."""
        return OUTER[self.atoms[i][0]] - self.lone[i] - self.order(i)

    @property
    def charges(self):
        return [self.charge(i) for i in range(len(self.atoms))]

    @property
    def electrons(self):
        return sum(self.lone) + 2 * sum(self.bonds.values())

    def around(self, i):
        """The electrons that atom i counts as its own."""
        return self.lone[i] + 2 * self.order(i)

    @property
    def full(self):
        return all(self.around(i) == ROOM.get(a[0], 8) for i, a in enumerate(self.atoms))


class Inset:
    """A part of a canvas where one unit is one centimetre, for a canvas on which one centimetre is `cm` units."""

    def __init__(self, c, at, cm=2.5):
        self.c, self.o, self.k = c, np.asarray(at, float), cm

    def _p(self, p):
        return self.o + self.k * np.asarray(p, float)

    def path(self, pts, **kw):
        self.c.path([self._p(p) for p in pts], **kw)

    def segment(self, p, q, **kw):
        self.c.segment(self._p(p), self._p(q), **kw)

    def arrow(self, p, q, **kw):
        self.c.arrow(self._p(p), self._p(q), **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self._p(p), r * self.k, **kw)

    def point(self, p, **kw):
        self.c.point(self._p(p), **kw)

    def label(self, p, *a, **kw):
        self.c.label(self._p(p), *a, **kw)

    def text(self, p, *a, **kw):
        self.c.text(self._p(p), *a, **kw)


def dots(c, p, t, n, color):
    """A pair (or one electron) at p; t is the direction from the atom, in degrees."""
    v = m._turn(t + 90) * 1.75 * PT
    for q in ((p + v, p - v) if n == 2 else (p,)):
        c.path([q + (r * PT, s * PT) for r, s in ((-1, -1), (1, 1))], color=None)
        c.point(q, color=color, r=0.95 if n == 2 else 1.1)


def draw(c, d, at=(0.0, 0.0), bond=0.95, signs=True, color=None, light=(), angles=None, shared="line", lone=True, bad=()):
    """Draw it, with the first atom at `at`. light are atoms on a tint. angles {i: [...]} are the places of the lone
    electrons of atom i, then of its charge. shared: a "line", "dots" or "cut" for each pair. bad are atoms in the colour of
    a fault. Gives back the places of the atoms."""
    c.fixed = 1.0
    first = np.array(d.atoms[0][1:], float)
    w = m.Drawn(None, [np.asarray(at, float) + bond * (np.array(a[1:], float) - first) for a in d.atoms])
    for i, (sym, *_) in enumerate(d.atoms):
        if i in light:
            c.circle(w.at[i], 0.23, n=36, color=None, fill=tint(MARK, 0.82), layer=FILL)
        w.boxes[i] = m._letters(c, w.at[i], sym, color=BAD if i in bad else color)
    used = {i: [] for i in range(len(d.atoms))}
    for (i, j), n in d.bonds.items():
        p, q = w.at[i], w.at[j]
        u = m._unit(q - p)
        side = np.array([-u[1], u[0]])
        used[i].append(m._angle(u))
        used[j].append(m._angle(-u))
        s, e = p + m._leave(p, q, w.boxes[i]) * u, q - m._leave(q, p, w.boxes[j]) * u
        for k in range(n):
            off = (k - (n - 1) / 2) * (0.155 if shared == "line" else 0.2) * side
            if shared == "line":
                c.segment(s + off, e + off, width=m.LINE)
            elif shared == "cut":                                  # one dot of each pair on each side of the cut
                for f in (-1, 1):
                    c.point((p + q) / 2 + (k - (n - 1) / 2) * 0.19 * side + f * 0.1 * u, color="ink", r=1.0)
            else:
                mid = (s + e) / 2 + (k - (n - 1) / 2) * 0.15 * u
                dots(c, mid, m._angle(u), 2, "ink")
    for i, (sym, *_) in enumerate(d.atoms):
        ink = BAD if i in bad else color or el.word_colour(sym)
        q = d.charge(i) if signs else 0
        n = d.lone[i] if lone else 0
        things = [1] * (n % 2) + [2] * (n // 2)
        if not things and not q:
            continue
        given = (angles or {}).get(i)
        places = list(given) if given else m._spread(used[i], len(things) + bool(q), None, bool(q))
        if q:
            t = places.pop()
            words = (str(abs(q)) if abs(q) > 1 else "") + ("+" if q > 0 else "-")
            r = 0.02 + 0.08 * len(words)
            c.label(m._outside(w, i, t, r, 0.08, 2.6 if things else 1.0), f"\\mathord{{{words}}}", pos="center", color=ink, size="footnotesize", box=(2 * r, 0.18))
        for k, t in zip(things, places, strict=True):
            dots(c, m._outside(w, i, t, 0.8 * PT, 0.8 * PT, 1.7), t, k, ink)
    return w.at


# ------------------------------------------------------------------------------------------------ the molecules
S, V = 0.5, 0.866
WATER = Dots([("O", 0, 0), ("H", -V, -S), ("H", V, -S)], {(0, 1): 1, (0, 2): 1}, [4, 0, 0])
CO2 = Dots([("O", 0, 0), ("C", 1, 0), ("O", 2, 0)], {(0, 1): 2, (1, 2): 2}, [4, 0, 4])
CO2_BAD = Dots([("O", 0, 0), ("C", 1, 0), ("O", 2, 0)], {(0, 1): 3, (1, 2): 1}, [2, 0, 6])
CH2O = Dots([("C", 0, 0), ("O", 0, 1), ("H", -V, -S), ("H", V, -S)], {(0, 1): 2, (0, 2): 1, (0, 3): 1}, [0, 4, 0, 0])
CO = Dots([("C", 0, 0), ("O", 1, 0)], {(0, 1): 3}, [2, 2])
N2 = Dots([("N", 0, 0), ("N", 1, 0)], {(0, 1): 3}, [2, 2])
AMMONIA = Dots([("N", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0)], {(0, 1): 1, (0, 2): 1, (0, 3): 1}, [2, 0, 0, 0])
AMMONIUM = Dots([("N", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0), ("H", 0, 1)], {(0, 1): 1, (0, 2): 1, (0, 3): 1, (0, 4): 1})
SCN = [Dots([("S", 0, 0), ("C", 1, 0), ("N", 2, 0)], {(0, 1): a, (1, 2): 4 - a}, [8 - 2 * a, 0, 2 * a]) for a in (2, 1, 3)]
OZONE = [Dots([("O", 0, 0), ("O", V, S), ("O", 2 * V, 0)], {(0, 1): a, (1, 2): 3 - a}, [8 - 2 * a, 2, 2 + 2 * a]) for a in (1, 2)]

for _d, _n in ((WATER, 8), (CO2, 16), (CO2_BAD, 16), (CH2O, 12), (CO, 10), (N2, 10), (AMMONIA, 8), (AMMONIUM, 8), *((x, 16) for x in SCN), *((x, 18) for x in OZONE)):
    assert _d.electrons == _n and _d.full, _d
assert CO2.charges == [0, 0, 0] and CO2_BAD.charges == [1, 0, -1] and CO.charges == [-1, 1]
assert AMMONIUM.charges == [1, 0, 0, 0, 0]
assert [x.charges for x in SCN] == [[0, 0, -1], [-1, 0, 0], [1, 0, -2]]
assert [x.charges for x in OZONE] == [[-1, 1, 0], [0, 1, -1]]
