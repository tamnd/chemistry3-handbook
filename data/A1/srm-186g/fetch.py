#!/usr/bin/env python3
"""The two tables of the certificate of SRM 186g, the pH of phosphate buffers from 5 to 50 °C: check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the certificate to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "186g.pdf"
URL = "https://tsapps.nist.gov/srmext/certificates/" + NAME
DEGREES = [5, 10, 15, 20, 25, 30, 35, 37, 40, 45, 50]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "ph.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings are not the same")
    for name in ("1", "2"):
        part = [r for r in rows if r["table"] == name]
        t = [int(r["t_C"]) for r in part]
        p = [float(r["pH"]) for r in part]
        if t != DEGREES:
            fault(f"table {name}: the temperatures are wrong")
        for i in range(1, len(p)):
            if not 0 < p[i - 1] - p[i] < 0.03:
                fault(f"table {name}: the step from {t[i - 1]} to {t[i]} °C is wrong")
        for r in part:
            if not 0.0007 <= float(r["u_measurement"]) <= 0.0013 or r["U"] != "0.010":
                fault(f"table {name}: an uncertainty at {r['t_C']} °C is wrong")
        print(f"table {name}: {p[0]} at 5 °C, {p[DEGREES.index(25)]} at 25 °C, {p[-1]} at 50 °C")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file of 2026-12-23; compare the numbers by eye")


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
