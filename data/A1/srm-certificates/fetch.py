#!/usr/bin/env python3
"""Portions and values in six certificates of NIST (SRM 1548b, 3233, 84L, 136f, 919b, 186g): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the certificates to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {name: "https://tsapps.nist.gov/srmext/certificates/" + name for name in ("1548b.pdf", "3233.pdf", "84L.pdf", "136f.pdf", "919b.pdf", "186g.pdf")}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name in ("portions", "values"):
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    rows = table("extract", "portions")
    grams = [float(r["portion_g"]) for r in rows]
    if len(rows) != 10 or min(grams) != 0.1 or max(grams) != 10:
        fault("portions: not ten rows from 0.1 g to 10 g")
    if {r["meaning"] for r in rows} != {"smallest", "used", "more than"}:
        fault("portions: a meaning is wrong")
    for r in table("extract", "values"):
        part = float(r["plus_minus"]) / float(r["value"])
        if not 0 < part < 0.1:
            fault(f"values: the uncertainty of {r['quantity']} is not a small part of the value")
        print(f"{r['material']}, {r['quantity']}: {r['value']} {r['unit']}, expanded uncertainty {100 * part:.3g} percent of it")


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
