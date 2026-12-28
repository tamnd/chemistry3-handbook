#!/usr/bin/env python3
"""One cocoa butter with and without tempering, held at four temperatures (Declerck and others 2021): check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network

There is nothing to download. The numbers of extract/cooling.csv were typed on 2026-12-28 from Tables 4 and 5 of the paper,
read in the full text of Europe PMC (PMC7999663). The check looks at the order of the rows, and it prints what Chapter 3 of E3 says about them.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def check():
    faults = 0
    with open(os.path.join(HERE, "extract", "cooling.csv"), newline="", encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    if [(r["treatment"], r["hold_C"]) for r in table] != [(t, h) for t in ("not tempered", "tempered") for h in ("0", "5", "15", "25")]:
        faults += 1
        print("fault: want four rows without and four with tempering, at 0, 5, 15 and 25")
        return faults
    for bare, done in zip(table[:4], table[4:], strict=True):
        a, b = float(bare["end_of_melting_C"]), float(done["end_of_melting_C"])
        h, k = float(bare["heat_J_per_g"]), float(done["heat_J_per_g"])
        if not (a < b and h < k and done["forms"] == "beta2"):
            faults += 1
            print("fault: the tempered fat must melt later, take up more heat and be beta2:", done)
        print(f"{bare['hold_C']:>3} C: melts to the end {b - a:.1f} degrees later, heat {k / h:.2f} times as much")
    return faults


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if check() else 0)
