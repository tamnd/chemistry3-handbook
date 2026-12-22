#!/usr/bin/env python3
"""Four tables of NBS Circular 602, "Testing of Glass Volumetric Apparatus" (1959): check the typed numbers.

Table 9 (page 7), and Tables 10, 11 and 12 (page 8): the limits of error of flasks, transfer pipettes, burettes and cylinders.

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
SOURCES = {
    "nbscircular602.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular602.pdf",
}
ROWS = {"flasks": 12, "pipettes": 7, "burettes": 6, "cylinders": 9}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return [{k: float(v) if v else None for k, v in r.items()} for r in csv.DictReader(f)]


def check():
    tables = {name: table(name) for name in ROWS}
    for name, rows in tables.items():
        if len(rows) != ROWS[name]:
            fault(f"{name}: {len(rows)} rows and not {ROWS[name]}")
        for column in [k for k in rows[0] if k not in ("capacity_ml", "max_diameter_mm")]:
            pairs = [(r["capacity_ml"], r[column]) for r in rows if r[column] is not None]
            # a larger tool may be wrong by more millilitres, and never by a larger share
            for (v1, e1), (v2, e2) in zip(pairs, pairs[1:]):
                if not v1 < v2 or e1 > e2 or e2 / v2 > e1 / v1 * 1.0001:
                    fault(f"{name}, {column}: {e1} at {v1:g} mL and {e2} at {v2:g} mL")
            print(f"{name}, {column}: from {100 * pairs[0][1] / pairs[0][0]:.3g} to {100 * pairs[-1][1] / pairs[-1][0]:.3g} percent")
    for name, less, more in (("flasks", "contain_ml", "deliver_ml"), ("cylinders", "contain_ml", "deliver_ml"),
                             ("burettes", "burette_ml", "measuring_pipette_ml")):
        for r in tables[name]:
            if r[less] is not None and r[more] is not None and not r[less] < r[more]:
                fault(f"{name}, {r['capacity_ml']:g} mL: {less} is not below {more}")
    for r in tables["cylinders"]:
        mm = 1000 * r["contain_ml"] / (math.pi * r["max_diameter_mm"] ** 2 / 4)
        if not 0.45 < mm < 0.72:
            fault(f"cylinder of {r['capacity_ml']:g} mL: the limit is {mm:.2f} mm of its height")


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
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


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
