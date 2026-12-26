"""The numbers and the graph paper of T3, Chapter 3. An equation is a sum of formulas here, and nothing says how a reaction is run.

    frame = Paper(c, (1.6, 12.6), (1.2, 6.4), (0, 100), (0, 100))
    frame.bottom([0, 50, 100]); frame.left([0, 50, 100])
    c.segment(frame.at(10, 20), frame.at(30, 40))
"""

import math
import re

from _t3 import GONE, GREY, MASS, STRUT, tint
from _t3_numbers import GOT, KEPT, LADDER, NEW, OLD, ROADS, SALT, SAND, WATER_IN, WEIGHT

W = {**WEIGHT, "Ca": 40.078}


def molar(formula):
    """The molar mass in g/mol of a formula without brackets."""
    return sum(W[a] * int(n or 1) for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula))


# name: (kind, what goes in, the product, what leaves), each as (number, formula)
SUMS = {
    "glucose to fructose": ("rearrangement", [(1, "C6H12O6")], (1, "C6H12O6"), []),
    "fumaric acid and water to malic acid": ("addition", [(1, "C4H4O4"), (1, "H2O")], (1, "C4H6O5"), []),
    "ethene and acetic acid to ethyl acetate": ("addition", [(1, "C2H4"), (1, "C2H4O2")], (1, "C4H8O2"), []),
    "ethanal to ethyl acetate": ("addition", [(2, "C2H4O")], (1, "C4H8O2"), []),
    "ethanol to ethyl acetate": ("elimination", [(2, "C2H6O")], (1, "C4H8O2"), [(2, "H2")]),
    "ethanol to ethanal": ("elimination", [(1, "C2H6O")], (1, "C2H4O"), [(1, "H2")]),
    "malic acid to fumaric acid": ("elimination", [(1, "C4H6O5")], (1, "C4H4O4"), [(1, "H2O")]),
    "acetic acid and ethanol to ethyl acetate": ("substitution", [(1, "C2H4O2"), (1, "C2H6O")], (1, "C4H8O2"), [(1, "H2O")]),
    "lactic acid to lactide": ("substitution", [(2, "C3H6O3")], (1, "C6H8O4"), [(2, "H2O")]),
    "salt and limestone to soda": ("substitution", [(2, "NaCl"), (1, "CaCO3")], (1, "Na2CO3"), [(1, "CaCl2")]),
    "limestone to lime": ("elimination", [(1, "CaCO3")], (1, "CaO"), [(1, "CO2")]),
    "citric acid and baking soda to sodium citrate": ("substitution", [(1, "C6H8O7"), (3, "NaHCO3")], (1, "Na3C6H5O7"), [(3, "CO2"), (3, "H2O")]),
    "ethyl acetate and water to ethanol": ("substitution", [(1, "C4H8O2"), (1, "H2O")], (1, "C2H6O"), [(1, "C2H4O2")]),
    "water to hydrogen": ("elimination", [(2, "H2O")], (2, "H2"), [(1, "O2")]),
    "methane and water to hydrogen": ("substitution", [(1, "CH4"), (2, "H2O")], (4, "H2"), [(1, "CO2")]),
}


def mass(terms):
    return sum(n * molar(f) for n, f in terms)


def economy(name):
    """The atom economy in percent."""
    _, into, product, _ = SUMS[name]
    return 100 * mass([product]) / mass(into)


for _n, (_k, _in, _p, _out) in SUMS.items():                        # each equation is balanced: mass by mass and atom by atom
    assert abs(mass(_in) - mass([_p] + _out)) < 1e-6, _n
    _count = {}
    for _s, _t in ((1, _in), (-1, [_p] + _out)):
        for _c, _f in _t:
            for _a, _m in re.findall(r"([A-Z][a-z]?)(\d*)", _f):
                _count[_a] = _count.get(_a, 0) + _s * _c * int(_m or 1)
    assert not any(_count.values()), _n
assert [round(economy(n), 1) for n in SUMS] == [100, 100, 100, 100, 95.6, 95.6, 86.6, 83.0, 80.0, 48.9, 56.0, 58.1, 43.4, 11.2, 15.5]


def e_of(ae, y, spare=1.0):
    """E without solvent and water, from the atom economy, the yield and the share that the excess leaves, all between 0 and 1."""
    return 1 / (ae * y * spare) - 1


assert round(1 / (0.95 * 0.40), 2) == 2.63 and round(e_of(0.40, 0.95), 2) == 1.63
# the example with letters: A 100 and B 50 g/mol give P 120 and W 30; B is taken twice, and the yield is 90 percent
SPARE = 150 / 200
assert round(0.80 * SPARE * 0.90, 2) == 0.54 and round(e_of(0.80, 0.90, SPARE), 2) == 0.85
# the batch: raw material, solvent, the share of the solvent that comes back, and water, in kg for 1 kg
RAW, SOLVENT, BACK, RINSE = 2.2, 14.0, 0.90, 25.0


def batch(solvent=True, water=True, back=BACK):
    """E of the batch for a choice of what counts."""
    return RAW - 1 + (SOLVENT * (1 - back) if solvent else 0) + (RINSE if water else 0)


assert [round(x, 1) for x in (batch(False, False), batch(True, False), batch(), batch(back=0))] == [1.2, 2.6, 27.6, 40.2]
assert round(batch(True, False, 0) + 1, 1) == 16.2 and round(batch(back=0) + 1, 1) == 41.2


class Paper:
    """The frame of a graph: x and y in centimetres of the page, the ranges, and log scales on wish."""

    def __init__(self, c, x, y, xr, yr, xlog=False, ylog=False):
        self.c, self.x, self.y, self.xr, self.yr, self.xlog, self.ylog = c, x, y, xr, yr, xlog, ylog

    @staticmethod
    def _part(v, r, log):
        return (math.log10(v) - math.log10(r[0])) / (math.log10(r[1]) - math.log10(r[0])) if log else (v - r[0]) / (r[1] - r[0])

    def at(self, u, v):
        return (self.x[0] + self._part(u, self.xr, self.xlog) * (self.x[1] - self.x[0]), self.y[0] + self._part(v, self.yr, self.ylog) * (self.y[1] - self.y[0]))

    def bottom(self, ticks, says="", names=None, grid=False):
        c = self.c
        c.segment((self.x[0], self.y[0]), (self.x[1], self.y[0]), width=0.8)
        for i, t in enumerate(ticks):
            p = self.at(t, self.yr[0])
            c.segment(p, (p[0], p[1] - 0.1), width=0.8)
            if grid:
                c.segment(p, (p[0], self.y[1]), color="light", width=0.5)
            c.text((p[0], p[1] - 0.12), STRUT + (names[i] if names else f"{t:g}"), pos="below", size="small", gap=0)
        if says:
            c.text(((self.x[0] + self.x[1]) / 2, self.y[0] - 0.55), STRUT + says, pos="below", size="small", gap=0)

    def left(self, ticks, says="", names=None, grid=False):
        c = self.c
        c.segment((self.x[0], self.y[0]), (self.x[0], self.y[1]), width=0.8)
        for i, t in enumerate(ticks):
            p = self.at(self.xr[0], t)
            c.segment(p, (p[0] - 0.1, p[1]), width=0.8)
            if grid:
                c.segment(p, (self.x[1], p[1]), color="light", width=0.5)
            c.text((p[0] - 0.14, p[1]), STRUT + (names[i] if names else f"{t:g}"), pos="left", size="small", gap=0)
        if says:
            c.text((self.x[0] - 0.1, self.y[1] + 0.3), STRUT + says, pos="right", size="small", gap=0)


def bar(c, x, y, w, h, colour, hatch=False, gap=0.16):
    """A bar from its lower left corner. What leaves for good has the hatching of the heap."""
    if w <= 1e-6 or h <= 0:
        return
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(colour, 0.72 if hatch else 0.55), color=colour, width=0.7)
    if hatch:
        s = gap
        while s < w + h:
            p = (x + min(s, w), y + max(s - w, 0))
            q = (x + max(s - h, 0), y + min(s, h))
            c.segment(p, q, color=colour, width=0.5)
            s += gap


def split(c, x, y, w, h, share):
    """A bar of the width w for all that goes in: the product first, and then what leaves."""
    bar(c, x, y, w * share, h, MASS)
    bar(c, x + w * share, y, w * (1 - share), h, GONE, hatch=True)


def dot(c, p, mark="dot", colour="ink", r=0.09):
    """A mark on a map that reads without colour."""
    if mark == "square":
        c.polygon([(p[0] - r, p[1] - r), (p[0] + r, p[1] - r), (p[0] + r, p[1] + r), (p[0] - r, p[1] + r)], fill=colour, color=colour, width=0.6)
    elif mark == "ring":
        c.circle(p, r, fill="white", color=colour, width=1.2)
    else:
        c.circle(p, r, fill=colour, color=colour, width=0.6)


__all__ = ["BACK", "GOT", "GONE", "GREY", "KEPT", "LADDER", "MASS", "NEW", "OLD", "RAW", "RINSE", "ROADS", "SALT", "SAND", "SOLVENT", "SPARE", "SUMS", "WATER_IN", "Paper", "bar", "batch", "dot", "e_of",
           "economy", "mass", "molar", "split"]
