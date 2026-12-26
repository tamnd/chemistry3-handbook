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


def bands(folder):
    with open(os.path.join(HERE, folder, "bands.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def foretold(g):
    """The share of the heavier one of the two bands, in percent, after g generations, when each new helix has one old strand."""
    return 100 * (2 ** (1 - g) - 1) if g < 1 else 100 * 2 ** (1 - g)


def check():
    one, two = bands("extract"), bands("typed-again")
    if len(one) != 7 or len(two) != 7:
        fault("a table does not have seven rows")
    for a, b in zip(one, two):
        if any(a[k] != b[k] for k in ("generations", "experiment", "band_a", "band_b")):
            fault("the two readings do not name the same sample")
        g, p, q = float(a["generations"]), float(a["share_b_percent"]), float(b["share_b_percent"])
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
