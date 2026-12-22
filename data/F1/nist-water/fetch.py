#!/usr/bin/env python3
"""The density of water from 1 to 10 °C at 1.01325 bar, from the NIST Chemistry WebBook.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the table into FOLDER, and compare it with extract/density-1atm.csv as well
"""

import csv
import os
import sys
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/fluid.cgi"
ASK = {"Action": "Data", "Wide": "on", "ID": "C7732185", "Type": "IsoBar", "Digits": "7", "P": "1.01325", "THigh": "10", "TLow": "1",
       "TInc": "1", "RefState": "DEF", "TUnit": "C", "PUnit": "bar", "DUnit": "kg/m3", "HUnit": "kJ/mol", "WUnit": "m/s",
       "VisUnit": "uPa*s", "STUnit": "N/m"}
PAGE = "water.tsv"
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table():
    with open(os.path.join(HERE, "extract", "density-1atm.csv"), newline="", encoding="utf-8") as f:
        return [(float(r["t_C"]), float(r["density_kg_m3"])) for r in csv.DictReader(f)]


def top(rows, middle, h):
    """The top of the parabola through the rows at middle - h, middle and middle + h."""
    d = dict(rows)
    low, mid, high = d[middle - h], d[middle], d[middle + h]
    return middle - h * (high - low) / (2 * (high - 2 * mid + low))


def check():
    rows = table()
    if [t for t, _ in rows] != list(range(1, 11)):
        fault("the temperatures are not 1 to 10")
    slopes = [b[1] - a[1] for a, b in zip(rows, rows[1:])]
    for a, b in zip(slopes, slopes[1:]):
        if not 0.013 < a - b < 0.018:
            fault(f"the slope does not fall evenly: {a:.4f}, then {b:.4f}")
    one, two = top(rows, 4, 1), top(rows, 4, 2)
    if round(one, 2) != 3.98 or round(two, 2) != 4.00:
        fault(f"the tops are {one:.3f} and {two:.3f}")
    print(f"{len(rows)} densities; the top is at {one:.2f} °C from 3, 4 and 5 °C, and at {two:.2f} °C from 2, 4 and 6 °C")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(ASK), headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        found = [(float(r["Temperature (C)"]), float(r["Density (kg/m3)"])) for r in csv.DictReader(f, delimiter="\t")]
    if found != table():
        fault(f"the page has {found}")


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
