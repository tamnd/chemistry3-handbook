#!/usr/bin/env python3
"""Snow and springs of the granite of the Sierra Nevada (Feth, Roberson and Polzer 1964, Tables 2 and 3): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://pubs.usgs.gov/wsp/1535i/report.pdf"
NAME = "wsp1535i.pdf"
FILES = ["waters.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


MASS = {"SiO2": 60.084, "Ca": 40.078, "Mg": 24.305, "Na": 22.990, "K": 39.098, "HCO3": 61.017, "SO4": 96.06, "Cl": 35.45, "F": 18.998, "NO3": 62.004}
CHARGE = {"Ca": 2, "Mg": 2, "Na": 1, "K": 1, "HCO3": -1, "SO4": -2, "Cl": -1, "F": -1, "NO3": -1}


def check():
    rows = table("extract", "waters.csv")
    for water, limit in (("snow", 0.40), ("short_lived", 0.05), ("long_lived", 0.05)):
        plus = minus = 0.0
        for r in rows:
            charge = CHARGE.get(r["substance"], 0) * (0 if r[water] == "-" else float(r[water])) / MASS[r["substance"]] * 1000
            plus, minus = plus + max(charge, 0), minus + max(-charge, 0)
        print(f"{water}: {plus:.1f} micromole of plus charge and {minus:.1f} of minus charge in a litre")
        if abs(plus / minus - 1) > limit:
            fault(f"{water}: the charges differ by {100 * abs(plus / minus - 1):.0f} percent")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file of 2026-12-27; compare the numbers by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    for name in FILES:
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
