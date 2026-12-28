#!/usr/bin/env python3
"""Sea water, the mean river of the world, and the time that elements stay in the sea (Hem 1985, Tables 2, 3 and 7): check the typed numbers.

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
SOURCE = "https://pubs.usgs.gov/wsp/wsp2254/pdf/wsp2254a.pdf"
NAME = "wsp2254a.pdf"
FILES = ["waters.csv", "times-of-1963.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


MASS = {"Ca": 40.078, "Mg": 24.305, "Na": 22.990, "NaK": 22.990, "K": 39.098, "Sr": 87.62, "HCO3": 61.017, "SO4": 96.06, "Cl": 35.45, "F": 18.998, "NO3": 62.004, "Br": 79.904}
CHARGE = {"Ca": 2, "Mg": 2, "Na": 1, "NaK": 1, "K": 1, "Sr": 2, "HCO3": -1, "SO4": -2, "Cl": -1, "F": -1, "NO3": -1, "Br": -1}


def balance(name, amounts, limit):
    """amounts = {substance: mg in a litre}. The plus and the minus charges must agree within the limit."""
    plus = minus = 0.0
    for s, mg in amounts.items():
        charge = CHARGE.get(s, 0) * mg / MASS.get(s, 1)
        plus, minus = plus + max(charge, 0), minus + max(-charge, 0)
    off = (plus - minus) / (plus + minus)
    print(f"{name}: {plus:.3f} millimole of plus charge and {minus:.3f} of minus charge in a litre, {100 * off:+.1f} percent")
    if abs(off) > limit:
        fault(f"{name}: the charges do not agree")


def check():
    rows = table("extract", "waters.csv")
    for water in ("sea", "river"):
        balance(water, {r["substance"]: float(r[water]) for r in rows if r[water] != "-"}, 0.02)
    years = [float(r["years"]) for r in table("extract", "times-of-1963.csv")]
    if years != sorted(years, reverse=True):
        fault("the times do not fall from line to line")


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
            fault(f"{NAME} is not the file of 2026-12-28; compare the numbers by eye")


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
