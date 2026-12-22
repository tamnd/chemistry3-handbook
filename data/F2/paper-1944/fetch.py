#!/usr/bin/env python3
"""Table 2 of Consden, Gordon and Martin, 1944: get the image of the page and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the image of page 228 to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import re
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
IMAGE = "https://archive.org/download/sim_biochemical-journal_1944_38_3/page/n31_w2200.jpg"
COLUMNS = ("phenol_hcn", "phenol_nh3_3", "phenol_nh3_01", "phenol_coal_gas", "phenol_cupron", "collidine", "butanol_cupron", "butanol_nh3_3")

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def sums():
    """The names with "/" are files of this folder; the other one is the page image."""
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: want for want, name in (line.split() for line in f)}


def check():
    first, again = table("extract", "rf"), table("typed-again", "rf")
    if len(first) != 23 or len(again) != 23:
        fault(f"{len(first)} rows and {len(again)} rows, the table has 23")
    for a, b in zip(first, again):
        for column in ("amino_acid", *COLUMNS):
            if a[column] != b[column]:
                fault(f"{a['amino_acid']}: {column} is '{a[column]}' and '{b[column]}'")
        for column in COLUMNS:
            if a[column] and not (re.fullmatch(r"0\.\d\d", a[column])):
                fault(f"{a['amino_acid']}: {column} is '{a[column]}', and a value lies between 0 and 1 with two digits")
    if [r["amino_acid"] for r in table("extract", "formulas")] != [r["amino_acid"] for r in first]:
        fault("formulas.csv has other names than rf.csv")
    for name, want in sums().items():
        if "/" in name and sha256(os.path.join(HERE, name)) != want:
            fault(f"{name}: the checksum differs")
    print(f"rf: {len(first)} rows, typed two times")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "p228.jpg")
    if not os.path.exists(path):
        request = urllib.request.Request(IMAGE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as got, open(path, "wb") as f:
            f.write(got.read())
    if sha256(path) != sums()["p228.jpg"]:
        fault("p228.jpg is not the image of 2026-12-23; compare the numbers by eye")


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
