#!/usr/bin/env python3
"""The years of the case of the 2-norbornyl cation for Chapter 14 of volume O3.

usage: python fetch.py --check   compare the years and the sources of the two typed copies, and test the order and the words of the third column, without the network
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
    table = rows("extract", "dates.csv")
    if [(r["year"], r["source"]) for r in table] != [(r["year"], r["source"]) for r in rows("extract", "years-again.csv")]:
        fault("the two typed copies are not the same")
    years = [int(r["year"]) for r in table]
    if years != sorted(years):
        fault("the years are not in order")
    for r in table:
        if r["looks_at"] not in ("idea", "pass", "valley", "talk", "both"):
            fault(f"{r['year']}: {r['looks_at']} is not a word of the third column")
        if not r["source"]:
            fault(f"{r['year']}: no source")
    print(len(table), "events from", years[0], "to", years[-1])


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
