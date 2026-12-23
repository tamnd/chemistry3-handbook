#!/usr/bin/env python3
"""Liquid water from 1 to 61 °C at five pressures from 1 to 1000 bar, from the NIST Chemistry WebBook: the volume, and the entropy
that follows from it, for the data lab of P3, Chapter 6.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the five tables into FOLDER, and compare them with extract/ as well
"""

import csv
import os
import sys
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://webbook.nist.gov/cgi/fluid.cgi"
ASK = {"Action": "Data", "Wide": "on", "ID": "C7732185", "Type": "IsoBar", "Digits": "8", "RefState": "DEF", "TUnit": "C", "PUnit": "bar",
       "DUnit": "kg/m3", "HUnit": "kJ/mol", "WUnit": "m/s", "VisUnit": "uPa*s", "STUnit": "N/m", "TLow": "1", "THigh": "61", "TInc": "1"}
BARS = (1, 100, 200, 500, 1000)
MOLAR_MASS = 18.015268                 # g/mol, the one of the page
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(p):
    """The rows of one pressure: t in °C, V in cm3/mol, S, Cv and Cp in J/(mol K)."""
    with open(os.path.join(HERE, "extract", f"water-{p}bar.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.reader(f))
    return [tuple(float(x) for x in r) for r in rows[1:]]


def page(path):
    """The same rows from a file of the page, rounded as in extract/."""
    with open(path, encoding="utf-8") as f:
        return [(round(float(r["Temperature (C)"]), 2), round(1e6 * float(r["Volume (m3/kg)"]) * MOLAR_MASS / 1000, 5),
                 round(float(r["Entropy (J/mol*K)"]), 5), round(float(r["Cv (J/mol*K)"]), 4), round(float(r["Cp (J/mol*K)"]), 4))
                for r in csv.DictReader(f, delimiter="\t")]


def check():
    data = {p: table(p) for p in BARS}
    for p, rows in data.items():
        if [r[0] for r in rows] != list(range(1, 62)):
            fault(f"the temperatures at {p} bar are not 1 to 61")
        for k in range(1, 60):          # the heat of a small step at constant pressure is Cp dT, so dS/dT = Cp/T
            slope = (rows[k + 1][2] - rows[k - 1][2]) / 2
            if abs(slope - rows[k][4] / (rows[k][0] + 273.15)) > 2e-4:
                fault(f"S and Cp do not agree at {p} bar and {rows[k][0]:.0f} °C")
    # The relation of the lab: the entropy that is lost under pressure is the swelling with the temperature times the pressure.
    for t in range(2, 61):
        k = t - 1
        swell = sum((data[p][k + 1][1] - data[p][k - 1][1]) / 2 for p in (1, 100)) / 2          # cm3/(mol K)
        ruler, page_says = -swell * 99 * 0.1, data[100][k][2] - data[1][k][2]                   # 1 bar cm3 = 0.1 J
        if abs(ruler - page_says) > 2e-4:
            fault(f"{t} °C: the volumes say {ruler:.4f} and the page says {page_says:.4f} J/(mol K)")
        if t in (2, 10, 25, 40, 60):
            print(f"{t} °C, from 1 to 100 bar: {ruler:.4f} from the volumes, {page_says:.4f} J/(mol K) from the page")
    coldest = [min(rows, key=lambda r: r[1])[0] for rows in data.values()]
    print("smallest volume at", ", ".join(f"{t:.0f} °C ({p} bar)" for p, t in zip(BARS, coldest)))
    if coldest[:2] != [4, 2]:
        fault("the smallest volume is not at 4 °C and at 2 °C")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for p in BARS:
        path = os.path.join(out, f"iso-{p}.tsv")
        if not os.path.exists(path):
            request = urllib.request.Request(URL + "?" + urllib.parse.urlencode(ASK | {"P": str(p)}), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(6)        # the robots file of the site asks for five seconds
        if page(path) != table(p):
            fault(f"iso-{p}.tsv is not extract/water-{p}bar.csv")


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
