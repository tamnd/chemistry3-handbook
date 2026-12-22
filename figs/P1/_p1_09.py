"""Shared by the figures of P1, Chapter 9: the colours, and the numbers of the bonds.

Bond lengths r_e in pm: Huber and Herzberg, constants of diatomic molecules, in the NIST Chemistry WebBook. Bond energies
D at 298.15 K in kJ/mol: from the enthalpies of formation in the CODATA key values (ATOMS and MOLECULES), so that each
number of the text has one source and is checked here. The curve of two hydrogen atoms and the density of the electrons
are calculated, see data/P1/pachucki-2010 and data/P1/h2-cloud.
"""

import csv
from pathlib import Path

import numpy as np

from chb.figlib import tint

PULL, PUSH = "#1D4ED8", "#B3471B"      # a force to the other atom, a force away from it
MARK = "#0F6868"                       # a line or a word that is not a thing
COPPER, SALT = "#B8693D", "#8FA3B0"
DATA = Path(__file__).resolve().parents[2] / "data" / "P1"

ATOMS = {"H": 217.998, "F": 79.38, "Cl": 121.301, "Br": 111.87, "I": 106.76, "N": 472.68, "O": 249.18}
MOLECULES = {"HH": 0, "FF": 0, "ClCl": 0, "BrBr": 30.91, "II": 62.42, "NN": 0, "OO": 0, "HF": -273.30, "HCl": -92.31,
             "HBr": -36.29, "HI": 26.50}
LENGTH = {"H2": 74.144, "F2": 141.193, "Cl2": 198.79, "Br2": 228.105, "I2": 266.63, "N2": 109.7685, "O2": 120.752,
          "HF": 91.6808, "HCl": 127.4552, "HBr": 141.4435, "HI": 160.916}


def energy(name):
    """The bond energy of a molecule of two atoms in kJ/mol, from the enthalpies of formation."""
    a, b = (name[:-1],) * 2 if name.endswith("2") else ("H", name[1:])
    return ATOMS[a] + ATOMS[b] - MOLECULES[a + b]


ENERGY = {name: energy(name) for name in LENGTH}
assert round(ENERGY["H2"], 1) == 436.0 and round(ENERGY["N2"], 1) == 945.4
assert round(ENERGY["F2"], 1) == 158.8 and round(ENERGY["Cl2"], 1) == 242.6


def table(folder, name):
    """The rows of data/P1/folder/extract/name.csv as numbers."""
    with open(DATA / folder / "extract" / f"{name}.csv", encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def spline(xs, ys):
    """The smooth curve through the points: cubic pieces, with no bend at the two ends."""
    x, y = np.asarray(xs, float), np.asarray(ys, float)
    h, n = np.diff(x), len(x)
    a, r = np.eye(n), np.zeros(n)
    for i in range(1, n - 1):
        a[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]
        r[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    m = np.linalg.solve(a, r)

    def at(u):
        i = min(max(int(np.searchsorted(x, u)) - 1, 0), n - 2)
        p, q = (x[i + 1] - u) / h[i], (u - x[i]) / h[i]
        return float(p * y[i] + q * y[i + 1] + ((p ** 3 - p) * m[i] + (q ** 3 - q) * m[i + 1]) * h[i] ** 2 / 6)

    return at


_curve = table("pachucki-2010", "h2-curve")
energy_at = spline([r["d_pm"] for r in _curve], [r["E_kJ_per_mol"] for r in _curve])     # pm to kJ/mol, two H atoms
# The numbers of the text and of the answers.
assert [round(energy_at(d)) for d in (50, 74.14, 200)] == [-274, -458, -58]


def two_atoms(c, x, y, d, scale=0.012, force=0.0, r=53.0):
    """Two hydrogen atoms with their nuclei d pm apart and the middle at (x, y): clouds as pale discs of the radius r,
    nuclei as dots. force is the length of the arrows: more than 0 when they pull, less than 0 when they push."""
    half = scale * d / 2
    for s in (-1, 1):
        c.circle((x + s * half, y), scale * r, fill=tint(MARK, 0.8), color=MARK, width=0.6)
    for s in (-1, 1):
        c.circle((x + s * half, y), scale * r, color=MARK, width=0.6)
        c.point((x + s * half, y), r=1.9)
        if force:
            c.arrow((x + s * half, y), (x + s * (half - force), y), color=PULL if force > 0 else PUSH, width=1.6)


# ------------------------------------------------------------------------------- the account of the bonds, section 9.2
METHANE = -74.81                                       # kJ/mol, NBS Technical Note 270-3, page 107
COST = {"4 C-H": 716.68 + 4 * ATOMS["H"] - METHANE, "2 O2": 4 * ATOMS["O"]}
PAY = {"CO2": 716.68 + 2 * ATOMS["O"] + 393.51, "2 H2O": 2 * (2 * ATOMS["H"] + ATOMS["O"] + 241.826)}
assert [round(v + 1e-9, 1) for v in (*COST.values(), *PAY.values())] == [1663.5, 996.7, 1608.6, 1854.0]
UP, DOWN = sum(COST.values()), sum(PAY.values())
assert (round(UP, 1), round(DOWN, 1), round(DOWN - UP, 1)) == (2660.2, 3462.6, 802.4)


__all__ = ["COPPER", "COST", "DOWN", "ENERGY", "LENGTH", "MARK", "PAY", "PULL", "PUSH", "SALT", "UP", "energy_at", "table",
           "tint", "two_atoms"]
