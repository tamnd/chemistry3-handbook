#!/usr/bin/env python3
"""The masses of 2000 coins of one euro: get the list, compute the means of 25 neighbours, and check them.

Z. Shkedy, M. Aerts and H. Callaert, Journal of Statistics Education 14(2), 2006. The list itself has no licence, so it is
not in this folder: only the means and the standard deviations that this program computes from it.

usage:
  python3 -I fetch.py DIR           download the list to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   download, and write extract/ again
"""

import csv
import hashlib
import math
import os
import statistics
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = "euroweight.dat.txt"
SOURCES = {FILE: "https://jse.amstat.org/datasets/euroweight.dat.txt"}
PART = 25                                              # coins in one part, neighbours in the list
PARTS = os.path.join(HERE, "extract", "parts.csv")
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def extract(path):
    """The table of extract/ as text: one row for each part of 25 coins, in the order of the list."""
    with open(path, encoding="ascii") as f:
        rows = [line.split() for line in f if line.strip()]
    if [int(r[0]) for r in rows] != list(range(1, 2001)) or any(int(r[2]) != i // 250 + 1 for i, r in enumerate(rows)):
        fault("the list has not 2000 coins in eight packages of 250")
    mass = [float(r[1]) for r in rows]
    out = ["package,part,mean_g,s_g"]
    for i in range(0, 2000, PART):
        v = mass[i:i + PART]
        out.append(f"{i // 250 + 1},{i % 250 // PART + 1},{statistics.mean(v):.5f},{statistics.stdev(v):.5f}")
    return "\n".join(out) + "\n"


def near(name, found, printed, by):
    if abs(found - printed) > by:
        fault(f"{name} is {found:.5f} and not {printed}")


def check():
    with open(PARTS, newline="", encoding="utf-8") as f:
        rows = [(int(r["package"]), int(r["part"]), float(r["mean_g"]), float(r["s_g"])) for r in csv.DictReader(f)]
    if [(k, p) for k, p, _, _ in rows] != [(k, p) for k in range(1, 9) for p in range(1, 11)]:
        fault("the table has not ten parts for each of the eight packages")
    package = [statistics.mean(m for k, _, m, _ in rows if k == n) for n in range(1, 9)]
    # The table of the paper gives the means of the packages with three decimals: 7.520, 7.523, 7.510 for the first three.
    for n, printed in zip((0, 1, 2), (7.520, 7.523, 7.510), strict=True):
        near(f"the mean of package {n + 1}", package[n], printed, 0.0006)
    # The squares inside the parts and between them add to the square of the whole list.
    whole = statistics.mean(package)
    square = sum((PART - 1) * s * s + PART * (m - whole) ** 2 for _, _, m, s in rows)
    near("the mean", whole, 7.5212, 0.00005)
    near("s of all coins", math.sqrt(square / 1999), 0.0344, 0.00005)
    near("the scatter of the packages", statistics.stdev(package), 0.0076, 0.00005)
    print(f"{len(rows)} parts of {PART} coins; mean {whole:.4f} g, s {math.sqrt(square / 1999):.4f} g; the means of the "
          f"packages scatter by {statistics.stdev(package):.4f} g")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-22; compare the numbers by eye")


def main(args):
    if len(args) != 1 + (args[:1] == ["--write"]):
        print(__doc__)
        return 2
    if args[0] == "--write":
        fetch(args[1])
        with open(PARTS, "w", encoding="utf-8") as f:
            f.write(extract(os.path.join(args[1], FILE)))
    elif args[0] != "--check":
        fetch(args[0])
        with open(PARTS, newline="", encoding="utf-8") as f:
            if f.read() != extract(os.path.join(args[0], FILE)):
                fault("extract/parts.csv is not what the list gives")
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
