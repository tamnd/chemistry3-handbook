#!/usr/bin/env python3
"""A PET after 0 to 4 rounds in an extruder: compare the two readings of the graphs.

usage:
  python3 -I fetch.py --check   check the numbers, without the network

The article has no data file. The graphs are Figures 3, 4, 5 and 9 of https://pmc.ncbi.nlm.nih.gov/articles/PMC12899093/.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]


def check():
    first, second = table("rounds"), table("rounds-second-reading")
    for a, b in zip(first, second, strict=True):
        for name in a:
            if abs(a[name] - b[name]) > 0.006 * max(a[name], b[name]):
                faults.append(f"round {a['rounds']:.0f}, {name}: {a[name]} against {b[name]}")
    for a, b in zip(first, first[1:], strict=False):
        if not (b["Mn"] < a["Mn"] and b["Mw"] < a["Mw"] and b["viscosity"] < a["viscosity"] and b["crystals"] > a["crystals"]):
            faults.append(f"round {b['rounds']:.0f}: a value goes the wrong way")


def main():
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    for f in faults:
        print("fault:", f)
    print("the two readings agree" if not faults else f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
