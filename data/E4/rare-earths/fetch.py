#!/usr/bin/env python3
"""Fourteen rare earths in a chondrite, in the crust and in two rocks of the Moon, and their radii: check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the sources to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {
    "moon.pdf": "https://ntrs.nasa.gov/api/citations/19720025156/downloads/19720025156.pdf",
    "crust.pdf": "https://pubs.usgs.gov/pp/0440d/report.pdf",
    "chondrite.pdf": "https://ntrs.nasa.gov/api/citations/20250008646/downloads/AbundancesLodders.pdf",
}
FILES = ["rare-earths.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    rows = {r["symbol"]: r for r in table("extract", "rare-earths.csv")}
    radii = [float(r["radius_8_pm"]) for r in rows.values()]
    if radii != sorted(radii, reverse=True):
        fault("the radii do not shrink from lanthanum to lutetium")
    order = list(rows)
    for a, b, c in zip(order, order[1:], order[2:]):
        if int(rows[b]["z"]) % 2 == 0 and int(rows[a]["z"]) + 2 == int(rows[c]["z"]):
            if not float(rows[b]["chondrite_ppm"]) > max(float(rows[a]["chondrite_ppm"]), float(rows[c]["chondrite_ppm"])):
                fault(f"{b} has an even charge number and is not more frequent than its two neighbours in the chondrite")
    for column in ("crust_ppm", "basalt_apollo_11_ppm", "anorthosite_15415_ppm"):
        times = {e: float(rows[e][column]) / float(rows[e]["chondrite_ppm"]) for e in ("Sm", "Eu", "Gd")}
        print(f"{column}: europium is {times['Eu'] / math.sqrt(times['Sm'] * times['Gd']):.2f} times the value between its neighbours")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, source in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(source, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(3)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-28; compare the numbers by eye")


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
