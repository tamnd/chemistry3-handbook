#!/usr/bin/env python3
"""Six invented partners for the paper ladders of Chapter 8 of P9.

usage:
  python3 -I fetch.py --check   compare the file with the numbers below and print who can jump
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OXIDIZED, REDUCED, LIGHT = 110, -120, 200  # hundredths of a volt: (M+/M), (M/M-), and the energy of the light
TAKERS = {"A": -40, "B": -95, "C": -160}
GIVERS = {"D": 45, "E": 80, "G": 140}


def main(args):
    if args != ["--check"]:
        print(__doc__)
        return 2
    with open(os.path.join(HERE, "extract", "partners.csv"), newline="", encoding="utf-8") as f:
        got = {r["partner"]: round(100 * float(r["volts"])) for r in csv.DictReader(row for row in f if not row.startswith("#"))}
    if got != {**TAKERS, **GIVERS}:
        print("fault: the file differs")
        return 1
    for name, v in TAKERS.items():
        print(f"{name} takes from the dye: dark {(v - OXIDIZED) / 100:+.2f} V, light {(v - OXIDIZED + LIGHT) / 100:+.2f} V")
    for name, v in GIVERS.items():
        print(f"{name} gives to the dye:   dark {(REDUCED - v) / 100:+.2f} V, light {(REDUCED + LIGHT - v) / 100:+.2f} V")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
