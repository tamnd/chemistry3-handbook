#!/usr/bin/env python3
"""Sunlight on the ground from 280 to 420 nm, and how strongly each wavelength reddens skin.

usage:
  python3 -I fetch.py DIR       get the spectrum into DIR, and compare the table with it
  python3 -I fetch.py --check   check the table only, without the network
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://raw.githubusercontent.com/pvlib/pvlib-python/2d0ed71e1308293b3081979404f8e90f2f2dde1e/pvlib/data/ASTMG173.csv"
faults = []


def redness(w):
    """The curve of the final rule of 2011 (Federal Register 76, 35620), for w in nm."""
    if w <= 298:
        return 1.0
    return 10 ** (0.094 * (298 - w)) if w <= 328 else 10 ** (0.015 * (140 - w))


def table():
    with open(os.path.join(HERE, "extract", "light.csv"), newline="", encoding="utf-8") as f:
        return {int(r["wavelength_nm"]): r for r in csv.DictReader(f)}


def fault(text):
    faults.append(text)
    print("fault:", text)


def check():
    rows = table()
    if sorted(rows) != list(range(280, 421)):
        fault("the table does not go from 280 to 420 nm in steps of 1 nm")
    for w, r in rows.items():
        if w <= 400 and abs(float(r["redness"]) - redness(w)) > 5e-4 * redness(w):
            fault(f"{w} nm: the redness is not the one of the rule")
        if not 0 <= float(r["ground_W_m2_nm"]) < float(r["space_W_m2_nm"]):
            fault(f"{w} nm: there is more light on the ground than in space")
    print(f"{len(rows)} wavelengths")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "ASTMG173.csv")
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    rows, seen = table(), 0
    with open(path, newline="", encoding="utf-8") as f:
        for r in csv.reader(f):
            try:
                w, space, ground = (float(x) for x in r[:3])
            except ValueError:
                continue
            if w in rows:
                seen += 1
                if (float(rows[w]["space_W_m2_nm"]), float(rows[w]["ground_W_m2_nm"])) != (space, ground):
                    fault(f"{w:g} nm: the table and the source differ")
    if seen != len(rows):
        fault(f"the source has {seen} of the {len(rows)} wavelengths")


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
