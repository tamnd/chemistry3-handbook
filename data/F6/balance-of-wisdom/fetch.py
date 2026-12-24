#!/usr/bin/env python3
"""The water weights of nine metals from the Book of the Balance of Wisdom (1121), in the translation of 1860.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the article as a PDF into FOLDER, and check its checksum and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "jstor-592172.pdf"
ADDRESS = "https://archive.org/download/jstor-592172/" + NAME
METALS = ["gold", "mercury", "lead", "silver", "bronze", "copper", "brass", "iron", "tin"]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def check():
    with open(os.path.join(HERE, "extract", "water-weights.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [r["metal"] for r in rows] != METALS:
        fault("the metals are not the nine of the page in the order of the page")
    last = 0
    for r in rows:
        parts = [int(r[k]) for k in ("mithqals", "daniks", "tassujs")]
        total = int(r["total_tassujs"])
        if parts[1] > 5 or parts[2] > 3:
            fault(f"{r['metal']}: more than 5 daniks or more than 3 tassujs")
        if (parts[0] * 6 + parts[1]) * 4 + parts[2] != total:
            fault(f"{r['metal']}: the three parts do not make {total} tassujs")
        if [int(s) for s in r["as_printed"].split()] != (parts if parts[2] else parts[:2]):
            fault(f"{r['metal']}: the printed fields are not the numbers of the row")
        if total <= last:
            fault(f"{r['metal']}: the list does not go from the dense metals to the light ones")
        last = total
        print(f"{r['metal']:8} {total:4} tassujs  {2400 / total:5.2f} g/cm3")


def fetch(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        sums = {name: value for value, name in (line.split() for line in f)}
    ask = urllib.request.Request(ADDRESS, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=300).read()
    with open(os.path.join(folder, NAME), "wb") as f:
        f.write(data)
    if hashlib.sha256(data).hexdigest() != sums[NAME]:
        fault(f"{NAME}: another file than that of 2026-12-24")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
