#!/usr/bin/env python3
"""A model of the mass of five solids in a slow oven. The sizes of the steps are computed, their places are chosen.

usage:
  python3 -I fetch.py DIR       nothing to download: the numbers are ours; checks them
  python3 -I fetch.py --check   the same

mass(solid, t) gives the share of the mass that is left at t degrees Celsius. Each step is the smooth curve
1 / (1 + exp(-(t - middle) / width)). The figures of M3 Chapter 3 import this file.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ATOMS = {"H": 1.008, "C": 12.011, "O": 15.999, "Mg": 24.305, "Al": 26.982, "Ca": 40.078}
SOLIDS = {
    "Al(OH)3": {"Al": 1, "O": 3, "H": 3}, "AlO(OH)": {"Al": 1, "O": 2, "H": 1}, "Al2O3": {"Al": 2, "O": 3},
    "CaCO3": {"Ca": 1, "C": 1, "O": 3}, "CaO": {"Ca": 1, "O": 1}, "Mg(OH)2": {"Mg": 1, "O": 2, "H": 2},
    "MgO": {"Mg": 1, "O": 1}, "H2O": {"H": 2, "O": 1}, "CO2": {"C": 1, "O": 2},
}


def molar(name):
    return sum(n * ATOMS[a] for a, n in SOLIDS[name].items())


def steps(solid):
    """The steps of a solid: share of the first mass that leaves, the middle and the width in degrees."""
    with open(os.path.join(HERE, "extract", "steps.csv"), newline="", encoding="utf-8") as f:
        return [(float(r["gas_count"]) * molar(r["gas"]) / molar(solid), float(r["middle_c"]), float(r["width_c"]))
                for r in csv.DictReader(f) if r["solid"] == solid]


def loss(solid):
    return sum(s for s, _, _ in steps(solid))


def mass(solid, t):
    return 1 - sum(s / (1 + math.exp(-(t - m) / w)) for s, m, w in steps(solid))


def check():
    """The atoms on both sides of each step are the same, so the losses follow from the formulas."""
    bad = 0
    with open(os.path.join(HERE, "extract", "steps.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        before = r["solid"] if r["order"] == "1" else next(q["left"] for q in rows if q["solid"] == r["solid"] and q["order"] == "1")
        for a in ATOMS:
            after = float(r["parts"]) * SOLIDS[r["left"]].get(a, 0) + float(r["gas_count"]) * SOLIDS[r["gas"]].get(a, 0)
            if abs(SOLIDS[before].get(a, 0) - after) > 1e-9:
                print("fault:", r["solid"], a)
                bad = 1
    for s in ("Al(OH)3", "AlO(OH)", "CaCO3", "Mg(OH)2"):
        print(f"{s}: loses {100 * loss(s):.2f} percent")
    return bad


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(check())
