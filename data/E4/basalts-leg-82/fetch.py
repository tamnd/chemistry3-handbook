#!/usr/bin/env python3
"""Rare earths in four basalts of the Atlantic floor (Hertogen and others 1985, Table 1): check the typed numbers.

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
SOURCE = "http://deepseadrilling.org/82/volume/dsdp82_22.pdf"
NAME = "dsdp82_22.pdf"
FILES = ["three-basalts.csv", "nine-elements.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


CHONDRITE = {"Ce": 0.633, "Nd": 0.482, "Sm": 0.156, "Eu": 0.0601, "Yb": 0.170, "Lu": 0.0255}  # ppm, lodders2025


def check():
    for r in table("extract", "three-basalts.csv"):
        times = {e: float(r[e]) / c for e, c in CHONDRITE.items()}
        print(r["sample"], ", ".join(f"{e} {v:.1f}" for e, v in times.items()), "times the chondrite")
        if (times["Ce"] > times["Yb"]) != (r["sample"] == "558-29-1"):
            fault(f"{r['sample']}: the slope of its pattern is not the one that the book tells")
    old = {r["sample"]: r for r in table("extract", "three-basalts.csv")}
    for r in table("extract", "nine-elements.csv"):
        for e in CHONDRITE:
            if r["sample"] in old and r[e] != old[r["sample"]][e]:
                fault(f"{r['sample']}: {e} differs between the two files")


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
