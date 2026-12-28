#!/usr/bin/env python3
"""Wrong letters in the messages of two bacteria (Traverse and Ochman 2016), and the share of whole messages that follows.

usage:
  python3 -I fetch.py --check   check the table and print the shares

The two numbers stand in the text of the paper. There is nothing to download.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
LENGTHS = (300, 1000, 3000, 10000)
WANT = {"Escherichia coli": (98.6, 95.5, 87.0, 62.9), "Buchnera aphidicola": (99.2, 97.3, 92.2, 76.4)}


def check():
    faults = 0
    with open(os.path.join(HERE, "extract", "rates.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        rate, more = float(r["errors_for_a_million_letters"]) / 1e6, float(r["uncertainty"]) / 1e6
        shares = [100 * (1 - rate) ** n for n in LENGTHS]
        low, high = 100 * (1 - rate - more) ** 10000, 100 * (1 - rate + more) ** 10000
        print(r["bacterium"], [round(s, 1) for s in shares], f"at 10,000 letters from {low:.0f} to {high:.0f}; half are whole at {math.log(2) / rate:,.0f} letters")
        faults += any(abs(s - w) > 0.06 for s, w in zip(shares, WANT[r["bacterium"]], strict=True))
    faults += len(rows) != 2
    print("fault: the table is not the one of the page" if faults else "the shares are those of the page")
    return faults


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(1 if check() else 0)
