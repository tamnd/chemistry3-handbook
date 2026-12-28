#!/usr/bin/env python3
"""The bands of Meselson and Stahl (1958): seven shares read twice from the pen tracings of their Figure 4b.

usage:
  python3 -I fetch.py --check   compare the two readings with each other and with the rule for "one old, one new"

Both readings were made from the scan of a page, one by a fit of two bells and one by the heights of the tops. There is nothing to download.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def bands():
    with open(os.path.join(HERE, "extract", "bands.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def foretold(g):
    """The share of the heavier one of the two bands, in percent, after g generations, when each new helix has one old strand."""
    return 100 * (2 ** (1 - g) - 1) if g < 1 else 100 * 2 ** (1 - g)


def check():
    rows = bands()
    if len(rows) != 7:
        fault("the table does not have seven rows")
    for a in rows:
        g, p, q = float(a["generations"]), float(a["share_b_percent"]), float(a["heights_percent"])
        print(f"{g:.1f} generations: {a['band_b']} {p:.0f} and {q:.0f} percent, foretold {foretold(g):.1f}")
        if abs(p - q) > 3:
            fault("the two readings differ by more than 3 points")
        if abs(p - foretold(g)) > 7:
            fault("a reading is more than 7 points away from the rule")


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
