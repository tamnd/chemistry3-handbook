#!/usr/bin/env python3
"""Rubidium and strontium in five stony meteorites (Murthy and Compston 1964, Table 7): check the typed numbers.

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
SOURCE = "https://ntrs.nasa.gov/api/citations/19650012120/downloads/19650012120.pdf"
NAME = "19650012120.pdf"
FILES = ["samples.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    pts = []
    for r in table("extract", "samples.csv"):
        both = [float(r[k]) for k in ("sr87_sr86", "sr_second") if r[k] != "-"]
        pts.append((float(r["rb87_sr86"]), sum(both) / len(both)))
    n = len(pts)
    mx, my = sum(x for x, _ in pts) / n, sum(y for _, y in pts) / n
    sxx, sxy = sum((x - mx) ** 2 for x, _ in pts), sum((x - mx) * (y - my) for x, y in pts)
    slope = sxy / sxx
    start = my - slope * mx
    s = math.sqrt(sum((y - start - slope * x) ** 2 for x, y in pts) / (n - 2) / sxx)
    age = math.log(1 + slope) / (math.log(2) / 4.97e10)
    print(f"{n} samples: slope {slope:.4f} with {s:.4f}, start {start:.4f}, age {age / 1e9:.2f} billion years")
    if n != 14 or abs(slope - 0.0658) > 0.0001 or abs(start - 0.6997) > 0.0001:
        fault("the line is not the line of the chapter")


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
