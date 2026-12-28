#!/usr/bin/env python3
"""The volume of salt under pressure (Decker and others, 1972, Table 13): check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the paper to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = "https://srd.nist.gov/JPCRD/jpcrd12.pdf"
NAME = "jpcrd12.pdf"
MODULUS = 237.0                 # kilobar, 1 divided by the compressibility 0.00422 at zero pressure

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder):
    with open(os.path.join(HERE, folder, "salt.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings are not the same")
    last = MODULUS
    for r in rows:
        loss = 1 - float(r["volume_ratio"])
        x, s = float(r["xray_kbar"]), float(r["shock_kbar"])
        if abs(s / x - 1) > 0.04:
            fault(f"at {r['volume_ratio']} the two rows are {100 * abs(s / x - 1):.1f} percent apart")
        if x / loss <= last:
            fault(f"at {r['volume_ratio']} the crystal gets softer, which the other numbers do not show")
        last = x / loss
        print(f"V/V0 = {r['volume_ratio']}: {x:.0f} and {s:.1f} kbar, pressure for each loss {last:.0f} kbar")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(SOURCE, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file of 2026-12-28; compare the numbers by eye")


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
