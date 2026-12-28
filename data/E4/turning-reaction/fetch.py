#!/usr/bin/env python3
"""Energies of the reaction of wollastonite with carbon dioxide (Robie and Hemingway 1995): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the sources to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"report.pdf": "https://pubs.usgs.gov/bul/2131/report.pdf"}
FILES = ["gibbs.csv", "volumes.csv"]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    rows = [{k: float(v) for k, v in r.items()} for r in table("extract", "gibbs.csv")]
    change = [(r["T_K"], r["calcite"] + r["quartz"] - r["wollastonite"] - r["CO2"]) for r in rows]
    for (t0, g0), (t1, g1) in zip(change, change[1:]):
        if g0 < 0 <= g1:
            turn = t0 - g0 * (t1 - t0) / (g1 - g0)
            print(f"{change[0][1]:.1f} kJ at 25 degrees, zero at {turn - 273.15:.0f} degrees Celsius")
            if abs(turn - 558) > 1:
                fault("the turning point is not the one of the chapter")
    solids = {r["substance"]: float(r["dfH_kJ_mol"]) for r in table("extract", "volumes.csv")}
    heat = solids["calcite"] + solids["quartz"] - solids["wollastonite"] - solids["CO2"]
    slope = -(change[4][1] - change[0][1]) / (change[4][0] - change[0][0])
    print(f"heat {heat:.1f} kJ, and from the slope of the energies {change[0][1] + 298.15 * slope:.1f}")
    if abs(heat - change[0][1] - 298.15 * slope) > 3:
        fault("heat and energies do not agree")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, address in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            body = f.read()
        if hashlib.sha256(body).hexdigest() != want[name]:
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
