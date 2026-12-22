#!/usr/bin/env python3
"""Table 19 of NBS Circular 44, "Polarimetry" (1914): the density of solutions of cane sugar at 20 degrees Celsius.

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
SOURCES = {
    "nbscircular44.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/nbscircular44.pdf",
}
# The mass of one gallon (3785.41 mL) of the solution in a vacuum, in g, as a second circular of the Bureau prints it for some rows (Circular 375, 1929, Table 1).
GALLON = 3785.4118
SECOND = {10: 3929.7, 25: 4177.3, 40: 4453.3, 45: 4552.0, 50: 4654.3, 55: 4760.2, 60: 4869.7}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "densities.csv"), newline="", encoding="utf-8") as f:
        return {int(r["sugar_percent"]): float(r["density_g_ml"]) for r in csv.DictReader(f)}


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings differ")
    if sorted(rows) != list(range(0, 70, 5)):
        fault("the rows are not 0 to 65 percent in steps of 5")
    for w, grams in SECOND.items():
        if abs(rows[w] * GALLON - grams) > 0.12:
            fault(f"{w} percent: {rows[w] * GALLON:.1f} g in a gallon and not {grams}")
    # each gram of sugar takes nearly the same room in the water, and a wrong digit would break the row
    water, room = rows[0], []
    for w, d in sorted(rows.items())[1:]:
        room.append((100 / d - (100 - w) / water) / w)
    if any(not 0 < b - a < 0.002 for a, b in zip(room, room[1:])):
        fault("the room of a gram of sugar jumps")
    print(f"the room of one gram of sugar: {room[0]:.4f} to {room[-1]:.4f} mL")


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
