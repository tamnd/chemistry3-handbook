#!/usr/bin/env python3
"""Steam between 140 and 200 °C and between 1 and 2 bar, from the NIST Chemistry WebBook: two lines of constant pressure and two of
constant temperature, for the two paths of the data lab of P3, Chapter 4.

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
ASK = {"Action": "Data", "Wide": "on", "ID": "C7732185", "Digits": "5", "RefState": "DEF", "TUnit": "C", "PUnit": "bar",
       "DUnit": "mol/l", "HUnit": "kJ/mol", "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m"}
T, P = "Temperature (C)", "Pressure (bar)"
TAKE = ("Volume (l/mol)", "Internal Energy (kJ/mol)", "Enthalpy (kJ/mol)", "Entropy (J/mol*K)")
BAR = {"Type": "IsoBar", "TLow": "140", "THigh": "200", "TInc": "5"}
THERM = {"Type": "IsoTherm", "PLow": "1", "PHigh": "2", "PInc": "0.1"}
# the file of the page, the file of extract/, the question, and the first column
TABLES = [
    ("isobar-1bar.tsv", "isobar-1bar.csv", BAR | {"P": "1"}, T),
    ("isobar-2bar.tsv", "isobar-2bar.csv", BAR | {"P": "2"}, T),
    ("isotherm-140C.tsv", "isotherm-140C.csv", THERM | {"T": "140"}, P),
    ("isotherm-200C.tsv", "isotherm-200C.csv", THERM | {"T": "200"}, P),
]
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return [tuple(float(x) for x in r) for r in rows[1:]]


def warm(rows, step):
    """The heat in J and the sum of q/T in J/K on a line of constant pressure, in steps of `step` °C."""
    d = {r[0]: r[3] for r in rows}
    legs = [(1000 * (d[t + step] - d[t]), t + step / 2 + 273.15) for t in range(140, 200, step)]
    return sum(q for q, _ in legs), sum(q / t for q, t in legs)


def press(rows, celsius):
    """The same for a line of constant temperature, from 1 to 2 bar, with the area under p against V as the work."""
    w = sum(100 * (a[0] + b[0]) / 2 * (a[1] - b[1]) for a, b in zip(rows, rows[1:]))
    q = 1000 * (rows[-1][2] - rows[0][2]) - w
    return q, q / (celsius + 273.15)


def check():
    one, two, cool, hot = (table(name) for _, name, _, _ in TABLES)
    if [r[0] for r in one] != list(range(140, 201, 5)) or [r[0] for r in two] != list(range(140, 201, 5)):
        fault("the temperatures are not 140 to 200")
    if [round(10 * r[0]) for r in cool] != list(range(10, 21)) or [round(10 * r[0]) for r in hot] != list(range(10, 21)):
        fault("the pressures are not 1 to 2 bar")
    for a, b in ((one[0], cool[0]), (one[-1], hot[0]), (two[0], cool[-1]), (two[-1], hot[-1])):
        if a[1:] != b[1:]:
            fault(f"two tables do not agree at a corner: {a} and {b}")
    for name, rows in (("1 bar", one), ("2 bar", two)):
        p = 1 if name == "1 bar" else 2
        for r in rows:
            if abs(r[2] + 0.1 * p * r[1] - r[3]) > 0.0015:
                fault(f"H is not U + pV at {name} and {r[0]:.0f} °C")
    a = [warm(one, 20), press(hot, 200)]
    b = [press(cool, 140), warm(two, 20)]
    qa, sa, qb, sb = (sum(x[k] for x in path) for path, k in ((a, 0), (a, 1), (b, 0), (b, 1)))
    whole = two[-1][4] - one[0][4]
    print(f"warm first: {qa:.0f} J and {sa:.3f} J/K; press first: {qb:.0f} J and {sb:.3f} J/K; the table says {whole:.2f} J/K")
    if max(abs(sa - whole), abs(sb - whole)) > 0.01 or abs(qa - qb) < 300:
        fault("the two paths do not lead to the entropy of the table")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for page, name, ask, first in TABLES:
        path = os.path.join(out, page)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(ASK | ask), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(6)        # the robots file of the site asks for five seconds
        with open(path, encoding="utf-8") as f:
            found = [tuple(float(r[c]) for c in (first, *TAKE)) for r in csv.DictReader(f, delimiter="\t")]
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
