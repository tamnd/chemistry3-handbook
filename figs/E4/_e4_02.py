"""Shared by the figures of E4, Chapter 2: the numbers of the two tables, the four classes with their letters, and small things to draw.

The numbers come from data/E4/crust-and-chondrite and data/E4/oxides-and-sulfides. Nothing is typed again here.
"""

import csv
import math
from pathlib import Path

from _e4_01 import (
    AIR,
    FILL,
    GREY,
    IRON,
    LINE,
    MAIN,
    MARK,
    MELT,
    ROCK,
    SULFUR,
    WRONG,
    rect,
    tint,
    words,
)

DATA = Path(__file__).resolve().parents[2] / "data" / "E4"
GOLD, WATER = "#D6A419", "#CFE3F5"
HUE = {"R": ROCK, "I": IRON, "S": SULFUR, "A": AIR}
WORD = {"R": "rock", "I": "iron", "S": "sulfur", "A": "air"}

# The table of the encyclopedia (refs/wikipediagoldschmidt2026). Two letters: the lists do not agree.
CLASS = {
    "A": "H He C N Ne Ar Kr Xe",
    "R": "Li Be B O F Na Mg Al Si P Cl K Ca Sc Ti Br Rb Sr Y Zr I Cs Ba La Ce Pr Nd Sm Eu Gd Tb Dy Ho Er Tm Yb Lu Hf Ta Th U",
    "I": "Fe Co Ni Ru Rh Pd Re Os Ir Pt Au",
    "S": "S Cu Zn Ga As Se Cd In Sn Sb Te Hg Tl Pb Bi",
    "RI": "Mn Cr V Nb Mo W",
    "SI": "Ag Ge",
}
CLASS_OF = {e: k for k, v in CLASS.items() for e in v.split()}
FOUR_AND_TWENTY = ["U", "Ba", "Sr", "Rb", "K", "W", "Ti", "Al", "Pb", "Na", "Ca", "Si", "O", "Mn", "Cu", "Ag", "Fe", "Mg", "Zn", "Co", "Cr", "Au", "Ni", "S"]


def _read(folder, name):
    with open(DATA / folder / "extract" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


_ROWS = _read("crust-and-chondrite", "crust-and-chondrite.csv")
CRUST_PPM = {r["symbol"]: float(r["crust_ppm"]) for r in _ROWS if r["crust_ppm"]}
STONE_PPM = {r["symbol"]: float(r["chondrite_ppm"]) for r in _ROWS}
_ENERGY = _read("oxides-and-sulfides", "energies.csv")
OXIDE = {r["formula"]: float(r["dfG298_kJ_per_mol"]) / int(r["oxygen_atoms"]) for r in _ENERGY if r["kind"] == "oxide"}      # for one mole of oxygen atoms
SULFIDE = {r["formula"]: float(r["dfG298_kJ_per_mol"]) for r in _ENERGY if r["kind"] == "sulfide"}
PAIR = {"Hg": ("HgO", "HgS"), "Cu": ("Cu2O", "Cu2S"), "Pb": ("PbO", "PbS"), "Zn": ("ZnO", "ZnS"), "Ni": ("NiO", "NiS"), "Mn": ("MnO", "MnS"), "Mg": ("MgO", "MgS"),
        "Fe": ("Fe0.947O", "FeS")}


def factor(e, friend="Al"):
    """The enrichment factor of the crust."""
    f = CRUST_PPM[e] / STONE_PPM[e]
    return f / (CRUST_PPM[friend] / STONE_PPM[friend]) if friend else f


def price(m):
    """What a metal loses when it gives one mole of oxygen atoms for one mole of sulfur atoms, in kJ."""
    o, s = PAIR[m]
    return SULFIDE[s] - OXIDE[o]


def trade(m):
    """MO + FeS -> MS + FeO, in kJ."""
    return price(m) - price("Fe")


def formula(s):
    """Al2O3 as text with low numbers."""
    return "".join(f"$_{ch}$" if ch.isdigit() else ch for ch in s)


def signed(v, digits=0):
    return f"${'+' if v > 0 else '-' if v < 0 else ''}{abs(v) + 1e-9:.{digits}f}$"


def oval(x, y, rx, ry, a0=0, a1=360, n=72):
    return [(x + rx * math.cos(math.radians(a0 + (a1 - a0) * i / n)), y + ry * math.sin(math.radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]


def hatch(c, x0, y0, x1, y1, colour, step=0.17, width=1.1):
    """Slanted lines in a box."""
    k = x0 - (y1 - y0) + step / 2
    while k < x1:
        a, b = max(k, x0), min(k + (y1 - y0), x1)
        if b > a:
            c.segment((a, y0 + a - k), (b, y0 + b - k), color=colour, width=width, layer=FILL)
        k += step


def element(c, x, y, e, w=0.36, h=0.42, letters=True):
    """One box of the periodic table with its middle at (x, y): the symbol, and the letter of the class under it."""
    k = CLASS_OF.get(e, "")
    first = HUE[k[0]] if k else GREY
    rect(c, x - w, y - h, x + w, y + h, colour=first if k else "#B9BEC6", width=0.9, fill=tint(first, 0.72 if k else 0.86), layer=FILL)
    if len(k) == 2:
        hatch(c, x - w, y - h, x + w, y + h, tint(HUE[k[1]], 0.6))
    low = letters and k
    words(c, x, y + (0.18 if low else 0), e)
    if low:
        words(c, x, y - 0.2, " ".join(k), colour="ink")


def atom(c, x, y, e, r=0.3, name=True):
    colour, share = {"Fe": (IRON, 0.62), "Ni": (MELT, 0.45), "O": (GREY, 0.78)}[e]
    c.circle((x, y), r, fill=tint(colour, share), color=colour, width=1.0, layer=MAIN)
    if name:
        words(c, x, y, e)


def pot(c, x0, x1, levels, wall=0.16):
    """A cut pot with layers: levels are (y0, y1, colour)."""
    for y0, y1, colour in levels:
        c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, color=colour, width=0.6, fill=tint(colour, 0.68), layer=FILL)
    y0, y1 = levels[-1][0], levels[0][1]
    c.path([(x0 - wall, y1), (x0 - wall, y0 - wall), (x1 + wall, y0 - wall), (x1 + wall, y1), (x1, y1), (x1, y0), (x0, y0), (x0, y1)], closed=True, color=LINE,
           width=0.8, fill="#A8A29A", layer=MAIN)


assert len(CLASS_OF) == sum(len(v.split()) for v in CLASS.values()) and len(FOUR_AND_TWENTY) == 24
assert sorted(FOUR_AND_TWENTY, key=factor, reverse=True) == FOUR_AND_TWENTY
assert abs(price("Fe") - 143.6) < 1e-9 and abs(trade("Pb") + 51.5) < 1e-9
__all__ = ["CLASS", "CLASS_OF", "CRUST_PPM", "FOUR_AND_TWENTY", "GOLD", "HUE", "MARK", "OXIDE", "STONE_PPM", "SULFIDE", "WATER", "WORD", "WRONG", "atom", "element", "factor",
           "formula", "hatch", "oval", "pot", "price", "signed", "trade"]
