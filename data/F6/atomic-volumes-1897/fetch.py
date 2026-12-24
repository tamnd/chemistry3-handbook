#!/usr/bin/env python3
"""Weight, density and atomic volume of 63 elements, from Table III of a book of 1897.

usage:
  python fetch.py --check     check the tables, without the network
  python fetch.py FOLDER      get the source into FOLDER, and compare it with the one that was read
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "pg54210.txt"
URL = "https://www.gutenberg.org/cache/epub/54210/pg54210.txt"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


SLIPS = {"Pd", "In"}      # see CITATION.md


def check():
    rows = table("volumes")
    if len(rows) != 63 or len({r["symbol"] for r in rows}) != 63:
        fault("there are not 63 different elements")
    weights = [float(r["weight_1897"]) for r in rows]
    if weights != sorted(weights):
        fault("the elements are not in the order of the weights")
    worst = 0
    for r in rows:        # the volume is the weight divided by the density; two printed volumes are not
        off = abs(float(r["weight_1897"]) / float(r["density"]) / float(r["volume"]) - 1) * 100
        if r["symbol"] in SLIPS:
            continue
        worst = max(worst, off)
        if off > 6:
            fault(f"{r['symbol']}: the volume is off by {off:.1f} percent")
    volume = [float(r["volume"]) for r in rows]
    peaks = [rows[i]["symbol"] for i in range(1, 62) if volume[i] > 30 and volume[i - 1] < volume[i] > volume[i + 1]]
    if peaks != ["K", "Rb", "Cs"]:
        fault(f"the high peaks are {peaks}")
    print(f"{len(rows)} elements; the volumes agree with weight and density to {worst:.1f} percent, but for {len(SLIPS)}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    ask = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    data = urllib.request.urlopen(ask, timeout=600).read()
    with open(os.path.join(out, SOURCE), "wb") as f:
        f.write(data)
    if hashlib.sha256(data).hexdigest() != want[SOURCE]:
        print(f"{SOURCE} is not the file that was read on 2026-12-24; compare the numbers by eye")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    check()
    if sys.argv[1] != "--check":
        fetch(sys.argv[1])
    sys.exit(1 if faults else 0)
