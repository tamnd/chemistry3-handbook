#!/usr/bin/env python3
"""The spectrum of methylene blue in water (S. Prahl, 1998): compare the extract with the page, and check it.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "mb-water.html"
URL = "https://omlc.org/spectra/mb/mb-water.html"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    e = {int(r["wavelength_nm"]): int(r["epsilon_L_per_mol_cm"]) for r in table("extract", "coefficients")}
    if len(e) != 79:
        fault(f"{len(e)} rows and not 79")
    top = max((l for l in e if l != 656), key=e.get)
    if top != 664 or not 70000 < e[top] < 80000:
        fault(f"the top is at {top} nm")
    if not math.isclose(sum(e[l] for l in (450, 760)) / 2, 661.5):
        fault("the values at 450 and 760 nm have changed")
    print(f"top at {top} nm with {e[top]} L/(mol cm); from 684 to 686 nm {100 * (e[686] / e[684] - 1):.1f} percent")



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
