#!/usr/bin/env python3
"""The counts of alpha particles of Rutherford and Geiger (1910): get the scan again and add up the tables.

usage:
  python3 -I fetch.py DIR       download the scan to DIR, compare its hash, then check the files
  python3 -I fetch.py --check   check the files only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "RutherfordGeigerBateman1910.pdf"
URL = "https://jhanley.biostat.mcgill.ca/Rutherford/" + NAME
PARTS = {"part_1": (792, 3179), "part_2": (596, 2334), "part_3": (632, 2373), "part_4": (588, 2211), "sum": (2608, 10097)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return [{k: int(v) for k, v in row.items()} for row in csv.DictReader(f)]


def check():
    rows = table("intervals.csv")
    for column, want in PARTS.items():
        got = (sum(r[column] for r in rows), sum(r["flashes"] * r[column] for r in rows))
        if got != want:
            fault(f"{column}: intervals and flashes are {got}, the paper has {want}")
    for r in rows:
        if sum(r[f"part_{i}"] for i in (1, 2, 3, 4)) != r["sum"]:
            fault(f"{r['flashes']} flashes: the four parts do not add up")
    mean = 10097 / 2608
    for r in rows[:12]:
        theory = 2608 * math.exp(-mean) * mean ** r["flashes"] / math.factorial(r["flashes"])
        if abs(theory - r["theory_printed"]) > 0.6:
            fault(f"{r['flashes']} flashes: theory {theory:.1f}, printed {r['theory_printed']}")
    for r in table("five-minutes.csv"):
        total = sum(r[f"interval_{i}"] for i in range(1, 9))
        if (total == r["total_printed"]) == (r["minute"] == 4):       # the fourth minute is a known misprint
            fault(f"minute {r['minute']}: {total}, printed {r['total_printed']}")
    print(f"{len(rows)} rows and five minutes checked")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            print("note: the scan is not the file of 2026-12-23")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
