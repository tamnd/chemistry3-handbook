#!/usr/bin/env python3
"""Rates of norbornyl esters and their relatives for Chapter 14 of volume O3.

usage: python fetch.py --check   compare the two typed copies, and compute the ratios of the two papers again, without the network

The tables stand on scanned pages. They were typed by hand, twice, and the pages are not kept here.
"""

import csv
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
    for name in ("rates-1966.csv", "factors-1974.csv"):
        if rows("extract", name) != rows("typed-again", name):
            fault(f"{name}: the two typed copies are not the same")
    table = {r["tosylate"]: r for r in rows("extract", "rates-1966.csv")}
    if len(table) != 8:
        fault(f"{len(table)} rates and not 8")
    for name, r in table.items():
        if not r["parent"]:
            continue
        ratio = float(r["k1_1e8_per_s"]) / float(table[r["parent"]]["k1_1e8_per_s"])
        printed = float(r["observed_against_parent"])
        print(f"{name}: {ratio:.4g} of the rate of {r['parent']}; the paper has {printed}")
        if abs(ratio - printed) > 0.05 * printed:
            fault(f"{name}: the ratio is not the one of the paper")
    factors = {r["equation"]: float(r["factor"]) for r in rows("extract", "factors-1974.csv")}
    five, endo = float(table["cyclopentyl"]["k1_1e8_per_s"]), float(table["endo-2-norbornyl"]["k1_1e8_per_s"])
    print(f"ring of six: {five / factors['4']:.2f}, exo-2-norbornyl: {endo * factors['6']:.0f}, both in 1e-8 per second")


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
