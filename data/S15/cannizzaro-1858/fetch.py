#!/usr/bin/env python3
"""Cannizzaro's table of 1858: get the picture of the page, and check the typed numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py --write     write extract/lab.csv again from extract/page-9.csv
  python fetch.py FOLDER      get the picture of page 9 into FOLDER, and check it and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
PAGES = {"page-9.jpg": "https://archive.org/download/sketchofcourseof00cannrich/page/leaf17_w1000.jpg"}
ELEMENTS = ["H", "C", "N", "O", "P", "S", "Cl", "Fe", "As", "Br", "I", "Hg"]
SMALLEST = {"H": 1, "C": 12, "N": 14, "O": 16, "Cl": Fraction(71, 2)}
LAB = ["hydrogen", "chlorine", "hydrogen chloride", "water", "ammonia", "dinitrogen monoxide", "nitrogen monoxide",
       "carbon monoxide", "carbon dioxide", "ethylene", "acetic acid", "diethyl ether", "phosphorus trichloride"]
LAB_ELEMENTS = ["H", "C", "N", "O", "P", "Cl"]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "page-9.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def short(x):
    return str(int(x)) if x == int(x) else str(float(x))


def lab():
    rows = {r["today"]: r for r in table("extract")}
    lines = ["gas,density_to_hydrogen,molecule," + ",".join(LAB_ELEMENTS)]
    for name in LAB:
        r = rows[name]
        lines.append(",".join([name, short(Fraction(r["molecule"]) / 2), r["molecule"], *[r[e] for e in LAB_ELEMENTS]]))
    return "\n".join(lines) + "\n"


def check():
    rows = table("extract")
    if len(rows) != 34:
        fault(f"{len(rows)} rows, and the page has 34")
    if rows != table("typed-again"):
        fault("the two typings are not the same")
    for r in rows:
        parts = sum(Fraction(r[e]) for e in ELEMENTS if r[e])
        if parts != Fraction(r["molecule"]):
            fault(f"{r['name']}: the parts have the sum {parts}, and the molecule has {r['molecule']}")
    for e, share in SMALLEST.items():
        found = [Fraction(r[e]) for r in rows if r[e]]
        if min(found) != share or any((x / share).denominator != 1 for x in found):
            fault(f"{e}: not each share is a whole number of times {share}")
        print(f"{e}: the smallest share is {short(share)}, in {len(found)} gases: {' '.join(short(x / share) for x in found)} times")
    with open(os.path.join(HERE, "extract", "lab.csv"), encoding="utf-8") as f:
        if f.read() != lab():
            fault("lab.csv is not what page-9.csv gives; run fetch.py --write")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in PAGES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            agent = "Mozilla/5.0 (compatible; textbook-source-check/1.0)"
            request = urllib.request.Request(url, headers={"User-Agent": agent})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set; compare the table by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] == "--write":
        with open(os.path.join(HERE, "extract", "lab.csv"), "w", encoding="utf-8") as f:
            f.write(lab())
        return 0
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
