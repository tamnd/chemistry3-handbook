#!/usr/bin/env python3
"""Heats and entropies of growth: get the scans of the papers and check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the scans to DIR, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SCANS = {"roberts1950.pdf": "https://nvlpubs.nist.gov/nistpubs/jres/44/jresv44n3p221_A1b.pdf",
         "gaur1982styrene.pdf": "https://srd.nist.gov/JPCRD/jpcrd202.pdf",
         "gaur1982acrylic.pdf": "https://srd.nist.gov/JPCRD/jpcrd209.pdf",
         "gaur1983carbon.pdf": "https://srd.nist.gov/JPCRD/jpcrd215.pdf"}
faults = []


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    for name in ("heats", "entropies"):
        first, second = table("extract", name), table("typed-again", name)
        keys = list(second[0])
        a, b = (sorted(tuple(r[k] for k in keys) for r in t) for t in (first, second))
        faults.extend(f"{name}: {x} against {y}" for x, y in zip(a, b, strict=True) if x != y)
    for r in table("extract", "heats"):
        if not 5 < float(r["kcal"]) < 30:
            faults.append(f"{r['monomer']}: {r['kcal']} kcal is outside of the range")
    for r in table("extract", "entropies"):
        if not -130 < float(r["polymer"]) - float(r["liquid"]) < -90:
            faults.append(f"{r['monomer']}: the entropy of growth is outside of the range")


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] != "--check":
        os.makedirs(sys.argv[1], exist_ok=True)
        for name, address in SCANS.items():
            urllib.request.urlretrieve(address, os.path.join(sys.argv[1], name))
            print("got", name)
            time.sleep(2)
    check()
    for f in faults:
        print("fault:", f)
    print("the typed numbers agree" if not faults else f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
