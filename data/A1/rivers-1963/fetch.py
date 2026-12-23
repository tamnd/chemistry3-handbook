#!/usr/bin/env python3
"""Fetch the source of the data set rivers-1963 and check the numbers.

D. A. Livingstone, "Chemical Composition of Rivers and Lakes", Data of Geochemistry, sixth edition, Chapter G, U.S. Geological
Survey Professional Paper 440-G (1963).

usage:
  python3 -I fetch.py DIR       download the report to DIR and compare its checksum, then check
  python3 -I fetch.py --check   check the numbers only, without the network

The check computes the balance of the charges of each row. A gap of more than 5 percent stands in the list OPEN below.
Date of the first download: 2026-12-23.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://pubs.usgs.gov/pp/0440g/report.pdf"
PDF = "report.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
# The molar mass in g/mol and the charge. Sodium and potassium in one number are counted as sodium.
IONS = {"HCO3-": (61.017, -1), "SO4^2-": (96.06, -2), "Cl-": (35.45, -1), "NO3-": (62.004, -1), "Ca^2+": (40.078, 2),
        "Mg^2+": (24.305, 2), "Na+": (22.990, 1), "K+": (39.098, 1), "Na+ and K+": (22.990, 1)}
OPEN = {"Oder", "Nile", "La Plata", "Rhine, Arnhem", "Derwent", "Amazon", "Shinano"}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def check():
    with open(os.path.join(HERE, "extract", "rivers.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 40 or len({(r["river"], r["place"]) for r in rows}) != 40:
        fault("the table has not forty waters")
    wide = set()
    for r in rows:
        meq = {k: 0.0 if math.isnan(float(r[k])) else float(r[k]) / m * abs(z) for k, (m, z) in IONS.items()}
        plus = sum(v for k, v in meq.items() if IONS[k][1] > 0)
        minus = sum(v for k, v in meq.items() if IONS[k][1] < 0)
        if math.isnan(float(r["Na+"])) == math.isnan(float(r["Na+ and K+"])):
            fault(f"{r['river']}: sodium must stand in one of the two columns")
        gap, hard = 100 * (plus - minus) / (plus + minus), (meq["Ca^2+"] + meq["Mg^2+"]) / 2
        if abs(gap) > 5:
            wide.add("Rhine, Arnhem" if r["river"] == "Rhine" else r["river"])
        print(f"{r['river']:13s} plus {plus:6.2f}, minus {minus:6.2f} meq/L, gap {gap:+6.1f} percent; hardness {hard:5.2f} mmol/L")
    if wide != OPEN:
        fault(f"the rows with a gap of more than 5 percent are {sorted(wide)}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        got = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if got != want.get(PDF):
        fault("the PDF file is not the one of 2026-12-23")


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
