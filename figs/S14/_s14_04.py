"""Shared by the figures of S14, Chapter 4: a drawer for dots and lines that counts the electrons itself.

`_s14.lewis` draws a molecule that has a record, and a wrong count is refused there. This chapter also needs drawings that are
not finished, drawings with a mistake, and molecules that break the rule of eight. `Dots` takes any drawing and counts it, and
each program asserts what the text says about it. Colours, dots and lines are those of `_s14`.
"""

import math
from dataclasses import dataclass, field

import numpy as np
from _s14 import LONE, MARK, SHARED, _gaps, page, pair
from chb.figlib import FILL, elements, tint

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

__all__ = ["AMMONIA", "AMMONIUM", "BAD", "CH3CL", "CHCL3", "CL2", "CO", "CO2", "ETHANOL", "ETHENE", "ETHER", "H2", "H2S", "HCL", "HF", "LONE",
           "MARK", "METHANE", "N2", "NEW", "O2", "OUTER", "OXONIUM", "OZONE", "PRICE", "S", "SHARED", "V", "WATER", "Dots", "draw", "page", "symbol",
           "words"]
