#!/usr/bin/env python3
"""Rates at which minerals dissolve (Palandri and Kharaka 2004) and the volume of a mole: check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://pubs.usgs.gov/of/2004/1068/pdf/OFR_2004_1068.pdf"
NAME = "OFR_2004_1068.pdf"
FILES = ["minerals.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    for r in table("extract", "minerals.csv"):
        k = 10 ** float(r["log_neutral"])
        if r["log_acid"] != "-":
            k += 10 ** (float(r["log_acid"]) - 5.6 * float(r["n"]))
        years = 1e-3 / (2 * k * float(r["volume_cm3_mol"]) * 1e-6) / 3.15576e7
        if not 0.1 < years < 1e8:
            fault(f"{r['mineral']}: a grain of 1 mm for {years:.3g} years is outside of what the chapter prints")
        print(f"{r['mineral']}: log k = {math.log10(k):.2f} at 25 C and pH 5.6, a grain of 1 mm for {years:.3g} years")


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
