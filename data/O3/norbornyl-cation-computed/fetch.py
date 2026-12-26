#!/usr/bin/env python3
"""The computed shape of the 2-norbornyl cation and of two relatives for Chapter 14 of volume O3.

usage: python fetch.py --check   compute the distances again from the places of the atoms, without the network

The places were computed for this book with PySCF 2 and geomeTRIC; CITATION.md has the method and the start of each molecule.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(*name):
    with open(os.path.join(HERE, *name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    places = {}
    for r in rows("extract", "places.csv"):
        places[r["molecule"], int(r["number"])] = [float(r[k]) for k in ("x_angstrom", "y_angstrom", "z_angstrom")]
    for r in rows("extract", "distances.csv"):
        for key, value in r.items():
            if key == "molecule":
                continue
            i, j = (int(part[1:]) for part in key.split("_"))
            d = math.dist(places[r["molecule"], i], places[r["molecule"], j])
            if abs(d - float(value)) > 0.001:
                fault(f"{r['molecule']} {key}: {d:.3f} and not {value}")
        print(r["molecule"], "C1-C6", r["C1_C6"], "C2-C6", r["C2_C6"])
    energies = [float(r["energy_kJ_per_mol"]) for r in rows("extract", "scan.csv")]
    if energies != sorted(energies) or energies[0] != 0:
        fault("the energy does not rise at each step away from the bridge")
    print("energies in kJ/mol:", *energies)


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
