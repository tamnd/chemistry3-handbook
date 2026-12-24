#!/usr/bin/env python3
"""The 129 amino acids of lysozyme from the white of a hen's egg (UniProt, entry P00698): check the letters and the numbers of the lab.

usage:
  python3 -I fetch.py DIR       download the entry to DIR and compare its letters 19 to 147 with the table, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://rest.uniprot.org/uniprotkb/P00698.fasta"
COUNTS = {"K": 6, "R": 11, "H": 1, "D": 7, "E": 2, "Y": 3, "C": 8}
PLUS = {"end": 8.00, "K": 10.40, "R": 12.3, "H": 6.54}             # pKa in a chain: the groups that are positive with their proton
MINUS = {"end": 3.67, "D": 3.67, "E": 4.25, "Y": 9.84}             # and those that are negative without it. All C are in S-S bonds
CHARGE = {7: 8.17, 9: 6.48, 10: 3.47, 11: -1.13}
ZERO = 10.72

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def letters():
    with open(os.path.join(HERE, "extract", "letters.csv"), newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if [int(r["place"]) for r in rows] != list(range(1, 130)):
        fault("the places are not 1 to 129")
    return "".join(r["letter"] for r in rows)


def charge(text, ph):
    n = {"end": 1, **{x: text.count(x) for x in COUNTS}}
    return sum(n[x] / (1 + 10 ** (ph - pka)) for x, pka in PLUS.items()) - sum(n[x] / (1 + 10 ** (pka - ph)) for x, pka in MINUS.items())


def check(text):
    for x, n in COUNTS.items():
        if text.count(x) != n:
            fault(f"{x}: {text.count(x)}, and the lab says {n}")
    for ph, z in CHARGE.items():
        print(f"pH {ph}: {charge(text, ph):+.2f}")
        if abs(charge(text, ph) - z) > 0.006:
            fault(f"the lab says {z:+.2f} at pH {ph}")
    low, high = 0.0, 14.0
    while high - low > 1e-9:
        middle = (low + high) / 2
        low, high = (middle, high) if charge(text, middle) > 0 else (low, middle)
    print(f"zero at pH {low:.2f}")
    if abs(low - ZERO) > 0.006:
        fault(f"the lab says {ZERO}")


def fetch(out, text):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "P00698.fasta")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        whole = "".join(row.strip() for row in f if not row.startswith(">"))
    if whole[18:147] != text:
        fault("the letters 19 to 147 of the entry are not those of the table")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    text = letters()
    if args[0] != "--check":
        fetch(args[0], text)
    check(text)
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
