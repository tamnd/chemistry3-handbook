#!/usr/bin/env python3
"""Boyle's table of 1662 on pressed air: get the pictures of the page, and check the typed numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py --write     write extract/pressure-volume.csv again from extract/condensation.csv
  python fetch.py FOLDER      get the pictures of page 60 of two copies into FOLDER, and check them and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ITEM = "https://archive.org/download/bim_early-english-books-1641-1700_"
PAGES = {
    "page-060-first-copy.jpg": ITEM + "a-defence-of-the-doctrin_boyle-robert_1662/page/n73_s1.jpg",
    "page-060-second-copy.jpg": ITEM + "new-experiments-physico-_boyle-robert_1662/page/n304_s1.jpg",
}
AIR = Fraction(233, 8)                 # inches of mercury, 29 1/8: the pressure of the outside air, column C
KPA = 0.0254 * 13595.1 * 9.80665 / 1000  # kPa for one inch of mercury at 0 °C and standard gravity
# the rows where the printed sum D is not B + C, with the difference in sixteenths of an inch
SUMS = {17: -1, 16: 10}
# the rows where the printed E is more than 1/8 of an inch from 1398/A1
THEORY = {42: -Fraction(1, 7)}
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def number(s):
    """'29 2/16' as an exact fraction."""
    return sum((Fraction(part) for part in s.split()), Fraction(0))


def table():
    with open(os.path.join(HERE, "extract", "condensation.csv"), newline="", encoding="utf-8") as f:
        return [{k: number(v) for k, v in row.items()} for row in csv.DictReader(f)]


def pressure_volume():
    lines = ["V_spaces,p_inHg,p_kPa,pV_inHg_spaces"]
    for r in table():
        v, p = int(r["A1"]), float(r["D"])
        lines.append(f"{v},{p:.4f},{p * KPA:.1f},{v * p:.1f}")
    return "\n".join(lines) + "\n"


def check():
    rows = table()
    if len(rows) != 25:
        fault(f"{len(rows)} rows, and the page has 25")
    for r in rows:
        v = int(r["A1"])
        if r["A2"] * 4 != v:
            fault(f"row {v}: four spaces are one inch, and {r['A2']} inches do not fit")
        off = (r["D"] - r["B"] - AIR) * 16
        if off != SUMS.get(v, 0):
            fault(f"row {v}: D is {off}/16 more than B + C")
        off = r["E"] - AIR * 48 / v
        if abs(off) > Fraction(1, 8) and off != THEORY.get(v):
            fault(f"row {v}: E is {off} away from the rule")
    pv = [float(r["A1"] * r["D"]) for r in rows]
    mean = sum(pv) / len(pv)
    scatter = (sum((x - mean) ** 2 for x in pv) / (len(pv) - 1)) ** 0.5
    with open(os.path.join(HERE, "extract", "pressure-volume.csv"), encoding="utf-8") as f:
        if f.read() != pressure_volume():
            fault("pressure-volume.csv is not what condensation.csv gives; run fetch.py --write")
    print(f"pV from {min(pv):.1f} to {max(pv):.1f}, mean {mean:.1f}, scatter {100 * scatter / mean:.2f} percent")
    print(f"rows whose printed sum does not fit: {sorted(SUMS)}; rows whose printed theory does not fit: {sorted(THEORY)}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in PAGES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file that was read for this data set; compare the table by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] == "--write":
        with open(os.path.join(HERE, "extract", "pressure-volume.csv"), "w", encoding="utf-8") as f:
            f.write(pressure_volume())
        return 0
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
