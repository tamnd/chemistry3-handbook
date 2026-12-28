#!/usr/bin/env python3
"""Ten partition coefficients between forsterite and melt, typed from a paper of the year 2000, and the check of the numbers of E4, Chapter 3.

usage:
  python3 -I fetch.py          say where the source is, and check
  python3 -I fetch.py --check  check the numbers of extract/, without the network

The table was typed by hand from Table 2 of the paper. The program computes the curve of the authors (best radius 63 pm, stiffness 143 GPa,
coefficient 1.7 at the best radius) at each radius and compares the measured numbers with it.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://www.chm.bris.ac.uk/pt/allan/Research/papers/partition-ammin-2000.pdf"
AVOGADRO, GAS = 6.02214076e23, 8.314462618
faults = []


def curve(r, best=63.0, stiff=143e9, top=1.7, kelvin=1873.15):
    """The model of a seat with a best radius (pm) and a stiffness (Pa)."""
    a, d = best * 1e-12, (r - best) * 1e-12
    return top * math.exp(-4 * math.pi * stiff * AVOGADRO * (a / 2 * d ** 2 + d ** 3 / 3) / (GAS * kelvin))


def check():
    with open(os.path.join(HERE, "extract", "coefficients.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(line for line in f if not line.startswith("#")))
    with open(os.path.join(HERE, "..", "ion-radii", "extract", "radii.csv"), encoding="utf-8") as f:
        size = {(r["ion"], r["charge"]): r["radius_pm"] for r in csv.DictReader(f) if r["neighbours"] == "6"}
    ratio = {}
    for r in rows:
        if float(size[r["ion"], r["charge"]]) != float(r["radius_pm"]):
            faults.append(f"{r['ion']}: the radius is not that of data/E4/ion-radii")
        ratio[r["ion"]] = float(r["coefficient"]) / curve(float(r["radius_pm"]))
        print(f"  {r['ion']}  {r['radius_pm']:>4s} pm  measured {float(r['coefficient']):.3g}  curve {curve(float(r['radius_pm'])):.3g}  ratio {ratio[r['ion']]:.2g}")
    for k in ("Mg", "Co", "Mn", "Cd", "Ca"):
        if not 0.65 < ratio[k] < 1.2:
            faults.append(f"{k} is not near the curve")
    if not (1.6 < ratio["Ni"] < 1.8 and ratio["Cu"] < 0.2 and ratio["Zn"] < 0.35 and 2 < ratio["Sr"] < 2.3 and ratio["Ba"] > 300):
        faults.append("nickel, copper, zinc, strontium or barium is not where the chapter says")


def main():
    if "--check" not in sys.argv:
        print("source, read and typed by hand:", SOURCE)
    check()
    for f in faults:
        print("fault:", f)
    print(f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
