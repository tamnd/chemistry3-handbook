"""Shared by the figures of F3, Chapter 2: the colours and the numbers of the flight of 1983.

LITRES, FACTOR, NEED and ASKED are from the report of the inquiry (Lockwood 1985, pages 41 and 42). KG_PER_LB is exact
(NIST SP 811, Appendix B.8). Each number that the text gives for the flight is checked here with an `assert`.
"""

import csv
from math import cos, pi, sin
from pathlib import Path

from chb.figlib import tint

GOOD = "#4C7391"         # the quantity that is wanted, grey-blue
POINT = "#B3471B"        # the point that a figure is about, red-brown
COUNT = "#5B3E8C"        # a count or a third quantity, violet
LATER = "#8A5A00"        # the fuel and the second case, brown

KG_PER_LB = 0.45359237
LITRES, FACTOR, NEED, ASKED = 3924 + 3758, 1.77, 22300, 5000
POUNDS = LITRES * FACTOR
BELIEVED = (LITRES + ASKED) * FACTOR                      # pounds, taken for kilograms
KG_PER_L = FACTOR * KG_PER_LB
ON_BOARD = LITRES * KG_PER_L
MISSING_L = (NEED - ON_BOARD) / KG_PER_L
REAL = (LITRES + ASKED) * KG_PER_L
assert (LITRES, f"{POUNDS:.0f}", f"{NEED - POUNDS:.0f}", f"{(NEED - POUNDS) / FACTOR:.0f}") == (7682, "13597", "8703", "4917")
assert (f"{KG_PER_L:.4f}", f"{ON_BOARD:.0f}", f"{NEED - ON_BOARD:.0f}", f"{16132 / 0.8029:.0f}") == ("0.8029", "6168", "16132", "20092")
assert (LITRES + ASKED, f"{REAL:.0f}", f"{REAL / NEED:.2f}", f"{BELIEVED:.0f}") == (12682, "10182", "0.46", "22447")
assert f"{13597 / KG_PER_LB:.0f}" == "29976"

SUGAR, WATER = 342.30, 18.015                             # g/mol, C12H22O11 and H2O

# The Mississippi at Luling Ferry, mean of a year from October 1964: data/P2/rivers-hem-1985.
MOLAR = {"Ca": 40.078, "Mg": 24.305, "Na": 22.990, "HCO3": 61.017, "SO4": 96.06, "Cl": 35.45, "NO3": 62.004, "N": 14.007}   # g/mol
CHARGE = {"Ca": 2, "Mg": 2, "Na": 1, "HCO3": 1, "SO4": 2, "Cl": 1, "NO3": 1}
CE = {"Ca": r"\mathrm{Ca^{2+}}", "Mg": r"\mathrm{Mg^{2+}}", "Na": r"\mathrm{Na^{+}}", "HCO3": r"\mathrm{HCO_3^{-}}",
      "SO4": r"\mathrm{SO_4^{2-}}", "Cl": r"\mathrm{Cl^{-}}", "NO3": r"\mathrm{NO_3^{-}}"}
NAMES = {"Ca^2+": "Ca", "Mg^2+": "Mg", "Na+": "Na", "HCO3-": "HCO3", "SO4^2-": "SO4", "Cl-": "Cl", "NO3-": "NO3"}
with (Path(__file__).resolve().parents[2] / "data/P2/rivers-hem-1985/extract/rivers.csv").open(encoding="utf-8") as f:
    ROWS = [r for r in csv.DictReader(f) if r["river"] == "mississippi" and r["constituent"] in NAMES]
MG = {NAMES[r["constituent"]]: float(r["mg_per_L"]) for r in ROWS}                        # mg/L
MMOL = {k: v / MOLAR[k] for k, v in MG.items()}                                          # mmol/L
MEQ = {k: v * CHARGE[k] for k, v in MMOL.items()}                                        # meq/L
assert all(abs(MEQ[NAMES[r["constituent"]]] - float(r["meq_per_L"])) < 0.001 for r in ROWS)
AS_N = MOLAR["NO3"] / MOLAR["N"]                         # grams of nitrate for one gram of nitrogen
assert f"{AS_N:.3f} {MG['NO3'] / AS_N:.2f} {MMOL['NO3']:.3f}" == "4.427 0.54 0.039"

# CODATA, in 1e-10 of 12 g: (year, distance of a mole of carbon-12 from 12 g, uncertainty). 2014 is before the change.
CARBON = ((2014, 0.0, 0.0), (2018, (11.9999999958 / 12 - 1) * 1e10, 0.0000000036 / 12 * 1e10),
          (2022, (12.0000000126 / 12 - 1) * 1e10, 0.0000000037 / 12 * 1e10))
assert [f"{d:.1f} {u:.1f}" for _, d, u in CARBON] == ["0.0 0.0", "-3.5 3.0", "10.5 3.1"]


def lock(c, x, y, colour, s=1.0):
    """A small closed lock: this side is exact. (x, y) is the middle of its body."""
    c.curve([(x + 0.13 * s * cos(k * pi / 10), y + 0.14 * s + 0.2 * s * sin(k * pi / 10)) for k in range(11)], color=colour, width=1.1)
    c.polygon([(x - 0.21 * s, y - 0.18 * s), (x + 0.21 * s, y - 0.18 * s), (x + 0.21 * s, y + 0.16 * s), (x - 0.21 * s, y + 0.16 * s)],
              color=colour, width=0.8, fill=colour)


def oval(x, y, a, b, start=0, stop=40):
    """Points of an ellipse with half axes a and b, from start to stop in fortieths of a turn."""
    return [(x + a * cos(k * pi / 20), y + b * sin(k * pi / 20)) for k in range(start, stop + 1)]


__all__ = ["AS_N", "CE", "CHARGE", "MEQ", "MG", "MMOL", "MOLAR", "SUGAR", "WATER", "CARBON", "lock", "oval", "ASKED", "BELIEVED", "COUNT", "FACTOR", "GOOD", "KG_PER_L", "KG_PER_LB", "LATER", "LITRES", "MISSING_L", "NEED",
           "ON_BOARD", "POINT", "POUNDS", "REAL", "tint"]
