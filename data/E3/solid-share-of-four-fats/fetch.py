#!/usr/bin/env python3
"""The solid share of four fats from plants at four temperatures (Fiore and others 2025): check the numbers.

usage:
  python fetch.py --check   check the numbers, without the network

There is nothing to download. The numbers of extract/solid.csv were typed on 2026-12-28 from Table 2 of the paper,
read in the full text of Europe PMC (PMC12006965). The check: no fat gets more solid when it gets warmer.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def check():
    faults = 0
    with open(os.path.join(HERE, "extract", "solid.csv"), newline="", encoding="utf-8") as f:
        table = list(csv.DictReader(f))
    for fat in ("MF1", "MF2", "MF3", "MF4"):
        rows = [r for r in table if r["fat"] == fat]
        low, high = ([float(r[k]) for r in rows] for k in ("solid_low_percent", "solid_high_percent"))
        if [r["temperature_C"] for r in rows] != ["20", "25", "30", "35"] or low != sorted(low, reverse=True) or high != sorted(high, reverse=True) or any(a > b for a, b in zip(low, high, strict=True)):
            faults += 1
            print("fault: the rows of", fat)
        print(fat, " ".join(f"{a:g} to {b:g}" if a != b else f"{a:g}" for a, b in zip(low, high, strict=True)))
    return faults


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        print(__doc__)
        sys.exit(2)
    sys.exit(1 if check() else 0)
