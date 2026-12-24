"""Shared by the figures of P7, Chapter 2: the staircase of the inner potential, the ten potentials against hydrogen, a cup with
two strips, the reading of a meter, and Henderson's formula for the border of two waters."""

import math

from _p7 import COPPER, METAL, STRUT, WATER, ZINC, tint
from _p7_numbers import F, MOLAR, heat

from chb.figlib import BACK, MARK

# The inner potential on the way through zinc and copper with two copper wires, V. The heights inside are invented.
STAIRS = (0.0, 0.45, 0.80, 1.10)

# Gibbs energies of formation in kJ/mol (thermo/nbs270.yaml), and the potentials against hydrogen that follow from them.
_G = {"Mg": -454.8, "Zn": -147.06, "Fe": -78.90, "Fe3": -4.7, "Pb": -24.43, "Cu": 65.49, "Ag": 77.11, "AgCl": -109.79,
      "Cl": -131.23, "Br": -103.96}
_K = F / 1000
POTENTIAL = {"Mg": _G["Mg"] / 2 / _K, "Zn": _G["Zn"] / 2 / _K, "Fe": _G["Fe"] / 2 / _K, "Pb": _G["Pb"] / 2 / _K,
             "AgCl": (_G["AgCl"] - _G["Cl"]) / _K, "Cu": _G["Cu"] / 2 / _K, "Fe32": (_G["Fe3"] - _G["Fe"]) / _K,
             "Ag": _G["Ag"] / _K, "Br2": -_G["Br"] / _K, "Cl2": -_G["Cl"] / _K}
assert [round(v, 3) for v in POTENTIAL.values()] == [-2.357, -0.762, -0.409, -0.127, 0.222, 0.339, 0.769, 0.799, 1.077, 1.360]
assert round(POTENTIAL["Cu"] - POTENTIAL["Zn"], 2) == 1.10


def volts(v, digits=3):
    """A number with its sign as math: +0.339, -0.762 or 0."""
    s = f"{abs(v):.{digits}f}"
    return "0" if float(s) == 0 else ("-" if v < 0 else "+") + s


def stairs(c, x, base, scale, levels=STAIRS, tops=None, colour="accent", width=1.6, dash="solid"):
    """The staircase over the borders x[0] to x[4]: flat in each phase and a jump at each border. base is the height of zero,
    scale is cm for each volt. tops gives the levels at the right end of each phase where one is not flat."""
    tops = levels if tops is None else tops
    pts = []
    for k in range(len(levels)):
        pts += [(x[k], base + scale * levels[k]), (x[k + 1], base + scale * tops[k])]
    c.path(pts, color=colour, width=width, dash=dash)


def phases(c, x, y0, y1, colours=(COPPER, ZINC, WATER, COPPER), names=("wire", "zinc", "water with ions", "copper"), at=None):
    """The parts of the cell as light columns behind a staircase, with their names below."""
    for k, colour in enumerate(colours):
        light = 0.88 if colour == WATER else 0.68
        c.path([(x[k], y0), (x[k + 1], y0), (x[k + 1], y1), (x[k], y1)], closed=True, color=None, fill=tint(colour, light), layer=BACK)
    for k in range(1, len(colours)):
        c.segment((x[k], y0), (x[k], y1), color="muted", width=0.5, layer=BACK)
    if names:
        for k, name in enumerate(names):
            c.text(((x[k] + x[k + 1]) / 2, y0 if at is None else at), STRUT + name, pos="below", gap=2)


def dial(c, x, y, words, r=0.42):
    """A meter for volts and, in a small window beside it, what it says."""
    c.circle((x, y), r, width=1.0, fill="white", layer=MARK)
    c.text((x, y), "V")
    if words:
        c.text((x, y + r), STRUT + words, pos="above", gap=1)


def slab(c, x0, x1, y0, y1, colour, words="", light=0.35):
    """One disc or strip of a pile, seen from the side."""
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, width=0.6, fill=tint(colour, light))
    if words:
        c.text(((x0 + x1) / 2, (y0 + y1) / 2), STRUT + words)


def henderson(one, two, table=MOLAR):
    """The potential of side 2 above side 1 in mV, for a border that is a plain mixture of the two solutions. one and two are
    dicts of mol/L by ion, for ions with one charge each. The border at which both conduct equally well needs no care here."""
    def crowd(s):
        return sum(table[i] * m for i, m in s.items())

    def lean(s):
        return sum((1 if i.endswith("+") else -1) * table[i] * m for i, m in s.items())
    a, b = crowd(one), crowd(two)
    ratio = 1 / a if abs(a - b) < 1e-9 * a else math.log(b / a) / (b - a)
    return -1000 * heat() * (lean(two) - lean(one)) * ratio


NEWER = {**MOLAR, "H+": 349.8, "K+": 73.5, "Cl-": 76.35}
_ACID, _FULL = {"H+": 0.1, "Cl-": 0.1}, {"K+": 4.16, "Cl-": 4.16}
assert abs(henderson(_ACID, _FULL) - 3.75) < 0.02 and abs(henderson(_ACID, _FULL, NEWER) - 4.66) < 0.03
assert round(henderson({"H+": 0.1, "Cl-": 0.1}, {"H+": 0.01, "Cl-": 0.01}), 1) == 38.2

__all__ = ["METAL", "NEWER", "POTENTIAL", "STAIRS", "dial", "henderson", "phases", "slab", "stairs", "volts"]
