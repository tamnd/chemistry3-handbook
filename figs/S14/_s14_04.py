"""Shared by the figures of S14, Chapter 4: a drawer for dots and lines that counts the electrons itself.

`_s14.lewis` draws a molecule that has a record, and a wrong count is refused there. This chapter also needs drawings that are
not finished, drawings with a mistake, and molecules that break the rule of eight. `Dots` takes any drawing and counts it, and
each program asserts what the text says about it. Colours, dots and lines are those of `_s14`.
"""

import csv
import math
from dataclasses import dataclass, field

import numpy as np
from _s14 import LONE, MARK, SHARED, _gaps, page, pair
from chb.figlib import FILL, elements, tint
from chb.figlib import physics as ph

OUTER = {"H": 1, "B": 3, "C": 4, "N": 5, "O": 6, "F": 7, "P": 5, "S": 6, "Cl": 7, "Br": 7, "I": 7, "He": 2}
BAD = "#B3471B"                                    # what is wrong or missing in a drawing
NEW = "#7C3AED"                                    # the pair that has moved
K = 96.485                                         # kJ/mol in 1 eV for each particle
# Average bond energies in kJ/mol: heats of formation of refs/wagman1968, with the C-H, N-H and O-H bond of methane, ammonia
# and water, as in P1 Chapters 9 and 10. H2, N2, O2 and Cl2 are from refs/cox1989.
H, C, N, O = 217.965, 716.682, 472.704, 249.17
CH, NH, OH = (C + 4 * H + 74.81) / 4, (N + 3 * H + 46.11) / 3, (O + 2 * H + 241.82) / 2
PRICE = {"C-C": (2 * C + 6 * H + 84.68 - 6 * CH) / K, "C=C": (2 * C + 4 * H - 52.26 - 4 * CH) / K, "C#C": (2 * C + 2 * H - 226.73 - 2 * CH) / K,
         "N#N": 2 * 472.68 / K, "O=O": 2 * 249.18 / K, "C-H": CH / K, "N-H": NH / K, "O-H": OH / K, "H-H": 2 * 217.998 / K}
assert [f"{PRICE[b]:.2f}" for b in ("C-C", "C=C", "C#C", "N#N", "O=O", "H-H")] == ["3.43", "6.11", "8.40", "9.80", "5.17", "4.52"]
assert [f"{PRICE[b]:.2f}" for b in ("C-H", "N-H", "O-H")] == ["4.31", "4.05", "4.80"]


@dataclass
class Dots:
    """A drawing: atoms (symbol, x, y) in bond lengths, bonds {(i, j): pairs}, lone electrons of each atom, the charge."""
    atoms: list
    bonds: dict = field(default_factory=dict)
    lone: list = None
    charge: int = 0

    def __post_init__(self):
        self.lone = list(self.lone or [0] * len(self.atoms))
        assert len(self.lone) == len(self.atoms)

    @property
    def brought(self):
        """The outer electrons that the atoms bring, less one for each plus."""
        return sum(OUTER[a[0]] for a in self.atoms) - self.charge

    @property
    def drawn(self):
        return sum(self.lone) + 2 * sum(self.bonds.values())

    def around(self, i):
        return self.lone[i] + 2 * sum(n for ij, n in self.bonds.items() if i in ij)

    @property
    def full(self):
        """Each atom has eight, H has two, and no electron is lost or found."""
        return self.drawn == self.brought and all(self.around(i) == (2 if a[0] in ("H", "He") else 8) for i, a in enumerate(self.atoms))

    @property
    def shared(self):
        return sum(self.bonds.values())

    @property
    def pairs(self):
        return sum(self.lone) // 2


def symbol(c, p, sym, colour=None, size="normalsize"):
    c.label(p, rf"\mathrm{{{sym}}}", pos="center", color=colour or elements.word_colour(sym), size=size)


def draw(c, d, at=(0.0, 0.0), bond=1.05, shared="line", bad=(), new=(), new_lone=(), light=(), angles=None, colour=None, lone_colour=None, brackets=False):
    """Draw it with the first atom at `at`. shared is "line", "dots" or None. bad are atoms in the colour of a mistake, light
    are atoms on a tint. new are bonds {(i, j): how many of its pairs} in the colour of what has moved, new_lone the same for
    lone pairs {i: how many}. angles {i: [degrees]} are the places of the lone electrons of an atom. brackets draws the
    brackets of an ion with its charge. Gives the places of the atoms."""
    new, new_lone, angles = dict(new), dict(new_lone), angles or {}
    first = np.array(d.atoms[0][1:], float)
    place = [np.asarray(at, float) + bond * (np.array(a[1:], float) - first) for a in d.atoms]
    used = [[] for _ in place]
    for i in light:
        c.circle(place[i], 0.27, color=None, fill=tint(MARK, 0.8), layer=FILL)
    for (i, j), n in d.bonds.items():
        p, q = place[i], place[j]
        v = (q - p) / math.hypot(*(q - p))
        w, turn = np.array([-v[1], v[0]]), math.degrees(math.atan2(v[1], v[0]))
        used[i].append(turn)
        used[j].append(turn + 180)
        a, b = (0.29 if len(d.atoms[k][0]) > 1 and abs(v[0]) > 0.5 else 0.23 for k in (i, j))
        for k in range(n):
            ink = NEW if k >= n - new.get((i, j), 0) else colour or SHARED
            s = k - (n - 1) / 2
            if shared == "line":
                c.segment(p + a * v + 0.11 * s * w, q - b * v + 0.11 * s * w, color=ink, width=1.2)
            elif shared == "dots":
                pair(c, (p + q) / 2 + 0.17 * s * v, turn, ink)
    for i, ((sym, *_), p) in enumerate(zip(d.atoms, place, strict=True)):
        n = d.lone[i]
        things = [2] * (n // 2) + [1] * (n % 2)
        spots = angles.get(i) or _gaps(used[i], len(things))
        if len(spots) != len(things):
            raise ValueError(f"atom {i}: {len(things)} lone things and {len(spots)} places")
        for k, (m, t) in enumerate(zip(things, spots, strict=True)):
            a = math.radians(t)
            r = 0.27 + (0.07 * abs(math.cos(a)) if len(sym) > 1 else 0)
            q = (p[0] + r * math.cos(a), p[1] + r * math.sin(a))
            ink = NEW if k >= len(things) - new_lone.get(i, 0) else lone_colour or LONE
            if m == 2:
                pair(c, q, t, ink)
            else:
                c.circle(q, 0.055, color=BAD, fill=BAD, width=0.3)
        symbol(c, p, sym, BAD if i in bad else colour)
    if brackets:
        lo, hi = np.min(place, axis=0) - 0.42, np.max(place, axis=0) + 0.42
        for x, s in ((lo[0], 1), (hi[0], -1)):
            c.path([(x + 0.12 * s, lo[1]), (x, lo[1]), (x, hi[1]), (x + 0.12 * s, hi[1])], color="ink", width=0.8)
        n = abs(d.charge)
        c.label((hi[0] + 0.08, hi[1]), (str(n) if n > 1 else "") + ("+" if d.charge > 0 else "-"), pos="right", gap=1)
    return place


def rings(c, d, at=(0.0, 0.0), big=0.5, small=0.34, over=0.27, count=(), grey=()):
    """The same drawing with a circle for the outer shell of each atom. Where two circles overlap lies the shared pair, so it
    is inside both. Only for molecules in which each atom is joined to one before it. count are atoms on a tint. Gives the
    places and the radii."""
    r = [small if a[0] == "H" else big for a in d.atoms]
    place, used = [np.asarray(at, float)], [[] for _ in d.atoms]
    for j in range(1, len(d.atoms)):
        i = next(a if b == j else b for a, b in d.bonds if j in (a, b) and min(a, b) < j)
        v = np.array(d.atoms[j][1:], float) - np.array(d.atoms[i][1:], float)
        v /= math.hypot(*v)
        place.append(place[i] + (r[i] + r[j] - over) * v)
    for i in count:
        c.circle(place[i], r[i], color=None, fill=tint(MARK, 0.8), layer=FILL)
    for i, p in enumerate(place):
        c.circle(p, r[i], color="muted" if i in grey else "ink", width=0.8)
    for (i, j), n in d.bonds.items():
        v = place[j] - place[i]
        turn = math.degrees(math.atan2(v[1], v[0]))
        used[i].append(turn)
        used[j].append(turn + 180)
        v /= math.hypot(*v)
        for k in range(n):
            pair(c, place[i] + (r[i] - over / 2 + 0.13 * (k - (n - 1) / 2)) * v, turn, SHARED, gap=0.07)
    for i, p in enumerate(place):
        for t in _gaps(used[i], d.lone[i] // 2):
            a = math.radians(t)
            pair(c, p + (r[i] - 0.12) * np.array([math.cos(a), math.sin(a)]), t, LONE)
        q = p
        if d.atoms[i][0] == "H":                   # the letter stands free of the other circle
            a = math.radians(used[i][0] + 180)
            q = p + 0.3 * r[i] * np.array([math.cos(a), math.sin(a)])
        symbol(c, q, d.atoms[i][0])
    return place, r


def hop(c, p, q, high=0.5, colour=NEW):
    """The way of a pair from p to q, as a dashed bow that ends in an arrow."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    a, b = p + (0, high), q + (0, high)
    pts = [(1 - t) ** 3 * p + 3 * t * (1 - t) ** 2 * a + 3 * t * t * (1 - t) * b + t ** 3 * q for t in np.linspace(0, 1, 60)]
    pts = [r for r in pts[:-1] if np.hypot(*(r - q)) > 0.24 or r[0] < (p[0] + q[0]) / 2] if q[0] > p[0] else \
          [r for r in pts[:-1] if np.hypot(*(r - q)) > 0.24 or r[0] > (p[0] + q[0]) / 2]
    c.path(pts, color=colour, width=1.1, dash="dashed")
    c.arrow(pts[-1], q, color=colour, width=1.1)


class Inset:
    """A part of a canvas on which one unit is `k` units, with its lower left corner at `at`. For `draw` in a panel."""

    def __init__(self, c, at, k):
        self.c, self.o, self.k = c, np.asarray(at, float), k

    def _p(self, p):
        return self.o + self.k * np.asarray(p, float)

    def segment(self, p, q, **kw):
        self.c.segment(self._p(p), self._p(q), **kw)

    def circle(self, p, r, **kw):
        self.c.circle(self._p(p), r * self.k, **kw)

    def label(self, p, *a, **kw):
        self.c.label(self._p(p), *a, **kw)


LEVELS = (10, 40, 160, 640, 2560)                 # electrons in a cubic nanometre, each four times the one before
CLOUD = "#1D4ED8"


def cloud(c, path, nuclei, at, k, box=(345, 245)):
    """The cloud of a molecule from a table of data/S14/clouds-of-three, as lines of equal density round `at`. nuclei are the
    places on the line in pm, and k is the size of 1 pm in centimetres."""
    with open(path, encoding="utf-8") as f:
        rows = [{a: float(b) for a, b in r.items()} for r in csv.DictReader(f)]
    zs, xs = sorted({r["z_pm"] for r in rows}), sorted({r["x_pm"] for r in rows})
    grid = np.log(np.maximum([r["cloud_e_per_nm3"] for r in rows], 1e-3)).reshape(len(xs), len(zs))
    step = zs[1] - zs[0]

    def f(z, x):
        i, p = divmod(min(abs(x), xs[-1] - 1e-6) / step, 1)
        j, q = divmod((min(max(z, zs[0]), zs[-1] - 1e-6) - zs[0]) / step, 1)
        i, j = int(i), int(j)
        return float((1 - p) * ((1 - q) * grid[i, j] + q * grid[i, j + 1]) + p * ((1 - q) * grid[i + 1, j] + q * grid[i + 1, j + 1]))

    for n, level in enumerate(LEVELS):
        for line in ph.contour(f, (-box[0], box[0], -box[1], box[1]), math.log(level), 140):
            c.polygon([(at[0] + k * z, at[1] + k * x) for z, x in line], fill=tint(CLOUD, 0.92 - 0.15 * n), color=CLOUD, width=0.6)
    for z in nuclei:
        c.point((at[0] + k * z, at[1]), r=1.5)


def words(c, p, t, colour="ink", size=None, pos="center"):
    c.label(p, r"\strut " + t, pos=pos, math=False, color=colour, size=size)


# ------------------------------------------------------------------------------------------------ the molecules
S, V = 0.5, 0.866
WATER = Dots([("O", 0, 0), ("H", -0.79, -0.61), ("H", 0.79, -0.61)], {(0, 1): 1, (0, 2): 1}, [4, 0, 0])
AMMONIA = Dots([("N", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0)], {(0, 1): 1, (0, 2): 1, (0, 3): 1}, [2, 0, 0, 0])
METHANE = Dots([("C", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0), ("H", 0, 1)], {(0, k): 1 for k in range(1, 5)})
HF = Dots([("H", 0, 0), ("F", 1, 0)], {(0, 1): 1}, [0, 6])
CL2 = Dots([("Cl", 0, 0), ("Cl", 1.1, 0)], {(0, 1): 1}, [6, 6])
H2 = Dots([("H", 0, 0), ("H", 1, 0)], {(0, 1): 1})
HCL = Dots([("H", 0, 0), ("Cl", 1.1, 0)], {(0, 1): 1}, [0, 6])
H2S = Dots([("S", 0, 0), ("H", -0.75, -0.66), ("H", 0.75, -0.66)], {(0, 1): 1, (0, 2): 1}, [4, 0, 0])
CH3CL = Dots([("C", 0, 0), ("H", -1, 0), ("H", 0, -1), ("Cl", 1.1, 0), ("H", 0, 1)], {(0, k): 1 for k in range(1, 5)}, [0, 0, 0, 6, 0])
CHCL3 = Dots([("C", 0, 0), ("Cl", -1.05, 0), ("Cl", 0, -1), ("Cl", 1.05, 0), ("H", 0, 1)], {(0, k): 1 for k in range(1, 5)}, [0, 6, 6, 6, 0])
O2 = Dots([("O", 0, 0), ("O", 1, 0)], {(0, 1): 2}, [4, 4])
N2 = Dots([("N", 0, 0), ("N", 1, 0)], {(0, 1): 3}, [2, 2])
CO = Dots([("C", 0, 0), ("O", 1, 0)], {(0, 1): 3}, [2, 2])
CO2 = Dots([("O", 0, 0), ("C", 1, 0), ("O", 2, 0)], {(0, 1): 2, (1, 2): 2}, [4, 0, 4])
ETHENE = Dots([("C", 0, 0), ("C", 1, 0), ("H", -S, V), ("H", -S, -V), ("H", 1 + S, V), ("H", 1 + S, -V)],
              {(0, 1): 2, (0, 2): 1, (0, 3): 1, (1, 4): 1, (1, 5): 1})
AMMONIUM = Dots([("N", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0), ("H", 0, 1)], {(0, k): 1 for k in range(1, 5)}, charge=1)
OXONIUM = Dots([("O", 0, 0), ("H", -1, 0), ("H", 0, -1), ("H", 1, 0)], {(0, k): 1 for k in range(1, 4)}, [2, 0, 0, 0], charge=1)
ETHANOL = Dots([("C", 0, 0), ("C", 1, 0), ("O", 2, 0), ("H", 3, 0), ("H", -1, 0), ("H", 0, 1), ("H", 0, -1), ("H", 1, 1), ("H", 1, -1)],
               {(0, 1): 1, (1, 2): 1, (2, 3): 1, (0, 4): 1, (0, 5): 1, (0, 6): 1, (1, 7): 1, (1, 8): 1}, [0, 0, 4, 0, 0, 0, 0, 0, 0])
ETHER = Dots([("C", 0, 0), ("O", 1, 0), ("C", 2, 0), ("H", 3, 0), ("H", -1, 0), ("H", 0, 1), ("H", 0, -1), ("H", 2, 1), ("H", 2, -1)],
             {(0, 1): 1, (1, 2): 1, (2, 3): 1, (0, 4): 1, (0, 5): 1, (0, 6): 1, (2, 7): 1, (2, 8): 1}, [0, 4, 0, 0, 0, 0, 0, 0, 0])
OZONE = Dots([("O", 0, 0), ("O", V, S), ("O", 2 * V, 0)], {(0, 1): 1, (1, 2): 2}, [6, 2, 4])
for _d in (WATER, AMMONIA, METHANE, HF, CL2, H2, HCL, H2S, CH3CL, CHCL3, O2, N2, CO, CO2, ETHENE, AMMONIUM, OXONIUM, ETHANOL, ETHER, OZONE):
    assert _d.full, _d

__all__ = ["AMMONIA", "AMMONIUM", "BAD", "CH3CL", "CHCL3", "CL2", "CO", "CO2", "ETHANOL", "ETHENE", "ETHER", "H2", "H2S", "HCL", "HF", "Inset", "LONE",
           "MARK", "METHANE", "N2", "NEW", "O2", "OUTER", "OXONIUM", "OZONE", "PRICE", "S", "SHARED", "V", "WATER", "Dots", "cloud", "draw", "hop", "page", "rings",
           "symbol", "words"]
