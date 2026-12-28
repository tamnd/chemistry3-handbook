#!/usr/bin/env python3
"""Radii of the ions of E4, taken from the copy of the table of R. D. Shannon in pymatgen, version 2023.9.10.

usage:
  python3 -I fetch.py DIR           download periodic_table.json to DIR (or use the one that is there), and compare with extract/
  python3 -I fetch.py --write DIR   the same, and write extract/radii.csv
  python3 -I fetch.py --check       check the numbers of extract/ only, without the network

Where an ion has two states of spin, the program takes the high one, as in minerals of the crust and of the upper mantle.
"""

import csv
import io
import json
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://raw.githubusercontent.com/materialsproject/pymatgen/v2023.9.10/pymatgen/core/periodic_table.json"
ROMAN = {4: "IV", 6: "VI", 8: "VIII", 12: "XII"}
# element, charge, numbers of neighbours
IONS = [("O", -2, (4, 6, 8)), ("Si", 4, (4, 6)), ("Al", 3, (4, 6)), ("Cr", 3, (6,)), ("Fe", 3, (4, 6, 8)), ("Ti", 4, (4, 6)),
        ("Li", 1, (4, 6, 8)), ("Na", 1, (6, 8, 12)), ("K", 1, (6, 8, 12)), ("Rb", 1, (6, 8, 12)), ("Cs", 1, (6, 8, 12)),
        ("Mg", 2, (4, 6, 8)), ("Ni", 2, (6,)), ("Cu", 2, (6,)), ("Zn", 2, (4, 6, 8)), ("Co", 2, (6, 8)), ("Fe", 2, (4, 6, 8)),
        ("Mn", 2, (6, 8)), ("Cd", 2, (6, 8)), ("Ca", 2, (6, 8, 12)), ("Eu", 2, (6, 8)), ("Sr", 2, (6, 8, 12)), ("Pb", 2, (6, 8, 12)),
        ("Ba", 2, (6, 8, 12)), ("Zr", 4, (6, 8)), ("U", 4, (6, 8)), ("Y", 3, (6, 8)),
        *((e, 3, (6, 8)) for e in "La Ce Pr Nd Sm Eu Gd Tb Dy Ho Er Tm Yb Lu".split())]
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def compute(path):
    with open(path, encoding="utf-8") as f:
        elements = json.load(f)
    out = [["ion", "charge", "neighbours", "radius_pm"]]
    for e, q, near in IONS:
        for n in near:
            kinds = elements[e]["Shannon radii"][str(q)][ROMAN[n]]
            out.append([e, q, n, f"{100 * (kinds.get('High Spin') or kinds[''])['ionic_radius']:g}"])
    return out


def check():
    def table(path):
        with open(path, encoding="utf-8") as f:
            return {(r["ion"], int(r["charge"]), int(r["neighbours"])): float(r["radius_pm"]) for r in csv.DictReader(f)}

    size = table(os.path.join(HERE, "extract", "radii.csv"))
    if list(size) != [(e, q, n) for e, q, near in IONS for n in near]:
        fault("the ions of extract/radii.csv are not those of the program")
    other = os.path.join(HERE, "..", "..", "M2", "distances-and-radii", "extract", "radii.csv")
    if os.path.exists(other):
        there = table(other)
        same = [k for k in size if k in there]
        for k in same:
            if size[k] != there[k]:
                fault(f"{k}: {size[k]} here and {there[k]} in M2")
        print(f"  {len(size)} radii, {len(same)} of them also in M2/distances-and-radii")
    for (e, q, n), r in size.items():
        if (e, q, n + 2) in size and size[e, q, n + 2] <= r:
            fault(f"{e}: more neighbours and no larger radius")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if "--check" not in sys.argv:
        if len(args) != 1:
            sys.exit(__doc__)
        os.makedirs(args[0], exist_ok=True)
        path = os.path.join(args[0], "periodic_table.json")
        if not os.path.exists(path):
            ask = urllib.request.Request(SOURCE, headers={"User-Agent": "generic-reader/1.0"})
            with urllib.request.urlopen(ask, timeout=60) as r, open(path, "wb") as f:
                f.write(r.read())
        out = io.StringIO()
        csv.writer(out, lineterminator="\n").writerows(compute(path))
        path = os.path.join(HERE, "extract", "radii.csv")
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(out.getvalue())
        elif open(path, encoding="utf-8").read() != out.getvalue():
            fault("extract/radii.csv is not what the source gives")
    check()
    print(f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
