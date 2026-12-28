#!/usr/bin/env python3
"""Partition coefficients for basalts and andesites (Arth 1976, Table 1): check the typed numbers.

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
SOURCE = "https://pubs.usgs.gov/journal/1976/vol4issue1/report.pdf"
NAME = "jres-1976-4-1.pdf"
FILES = ["basalt-and-andesite.csv", "low-and-high.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    rows = {r["element"]: r for r in table("extract", "basalt-and-andesite.csv")}
    earths = ["Ce", "Nd", "Sm", "Gd", "Yb", "Lu"]
    for mineral in ("orthopyroxene", "garnet"):
        line = [float(rows[e][mineral]) for e in earths]
        if line != sorted(line):
            fault(f"{mineral}: the coefficient does not rise from cerium to lutetium")
    for r in table("extract", "low-and-high.csv"):
        if not float(r["low"]) <= float(rows[r["element"]][r["mineral"]]) <= float(r["high"]):
            fault(f"{r['element']} in {r['mineral']}: the average does not lie between the lowest and the highest pair")
    eu = float(rows["Eu"]["plagioclase"])
    if not eu > 3 * float(rows["Sm"]["plagioclase"]):
        fault("plagioclase does not hold europium more than its neighbours")
    print(f"{len(rows)} elements in five minerals; garnet holds ytterbium {float(rows['Yb']['garnet']) / float(rows['Yb']['olivine']):.0f} times as strongly as olivine does")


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
