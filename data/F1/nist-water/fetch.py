#!/usr/bin/env python3
"""Water from the NIST Chemistry WebBook: its density at a constant pressure and at 25 °C, and its pressure when its volume cannot change.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the four tables into FOLDER, and compare them with extract/ as well
"""

import csv
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/fluid.cgi"
ASK = {"Action": "Data", "Wide": "on", "ID": "C7732185", "Digits": "7", "RefState": "DEF", "TUnit": "C", "PUnit": "bar",
       "DUnit": "kg/m3", "HUnit": "kJ/mol", "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
T, P, D = "Temperature (C)", "Pressure (bar)", "Density (kg/m3)"
# the file of the page, the file of extract/, the question, and the two columns that we take
TABLES = [
    ("water.tsv", "density-1atm.csv", {"Type": "IsoBar", "P": "1.01325", "TLow": "1", "THigh": "10", "TInc": "1"}, (T, D)),
    ("isobar.tsv", "density-1bar.csv", {"Type": "IsoBar", "P": "1", "TLow": "20", "THigh": "65", "TInc": "1"}, (T, D)),
    ("isotherm.tsv", "density-25C.csv", {"Type": "IsoTherm", "T": "25", "PLow": "1", "PHigh": "101", "PInc": "10"}, (P, D)),
    ("isochore.tsv", "pressure-closed.csv", {"Type": "IsoChor", "D": "997.048", "TLow": "25", "THigh": "65", "TInc": "5"}, (T, P)),
]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return [(float(a), float(b)) for a, b in rows[1:]]


def top(rows, middle, h):
    """The top of the parabola through the rows at middle - h, middle and middle + h."""
    d = dict(rows)
    low, mid, high = d[middle - h], d[middle], d[middle + h]
    return middle - h * (high - low) / (2 * (high - 2 * mid + low))


def check():
    rows = table("density-1atm.csv")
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

    warm, press, closed = dict(table("density-1bar.csv")), dict(table("density-25C.csv")), dict(table("pressure-closed.csv"))
    if list(warm) != list(range(20, 66)) or list(press) != list(range(1, 102, 10)) or list(closed) != list(range(25, 66, 5)):
        fault("the first columns are not as asked")
    if abs(warm[25] - press[1]) > 0.0001:
        fault("the two tables of the density do not agree at 25 °C and 1 bar")
    alpha = (warm[24] - warm[26]) / 2 / warm[25]
    kappa = (press[11] - press[1]) / 10 / press[1]
    first, second = (closed[30] - closed[25]) / 5, (closed[35] - closed[30]) / 5
    at25 = first - (second - first) / 2
    if abs(alpha / kappa - at25) > 0.05:
        fault(f"{alpha / kappa:.2f} bar/K from the densities and {at25:.2f} bar/K from the closed volume")
    print(f"alpha = {1e4 * alpha:.3f}e-4 /K and kappa = {1e5 * kappa:.3f}e-5 /bar at 25 °C; their ratio is {alpha / kappa:.2f} bar/K, "
          f"and the table of the closed volume gives {at25:.2f} bar/K")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for page, name, ask, columns in TABLES:
        path = os.path.join(out, page)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(ASK | ask), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(6)        # the robots file of the site asks for five seconds
        with open(path, encoding="utf-8") as f:
            found = [tuple(float(r[c]) for c in columns) for r in csv.DictReader(f, delimiter="\t")]
        if found != table(name):
            fault(f"{page} has {found}")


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
