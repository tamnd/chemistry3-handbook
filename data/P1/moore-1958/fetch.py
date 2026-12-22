#!/usr/bin/env python3
"""The ionization potentials of 1958 (NBS Circular 467, Volume III, Table 34): get the report, and check the typed numbers.

usage:
  python fetch.py --check     check the numbers, without the network
  python fetch.py FOLDER      get the report (28 MB) into FOLDER, and check it and the numbers
"""

import csv
import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "nbscircular467v3.pdf"          # the table is on the pages 38 and 39 of the file
URL = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/" + NAME
FACTOR = 1.239841984e-4 / 1.2395e-4    # volts for one wave number: CODATA 2022 over Birge 1941, the factor of the report
# single values of the NIST Atomic Spectra Database, version 5.12, read on 2026-12-22, in eV
TODAY = {"H": 13.598435, "He": 24.587389, "Li": 5.391715, "Be": 9.322699, "B": 8.298019, "C": 11.260288, "N": 14.53413,
         "O": 13.618055, "F": 17.42282, "Ne": 21.564541, "Na": 5.139077, "Mg": 7.646236, "Al": 5.985769, "Si": 8.15168,
         "P": 10.486686, "S": 10.360017, "Cl": 12.967633, "Ar": 15.759612, "K": 4.340664, "Ca": 6.113155}
FAR = {"Cl"}                           # its limit was not known well in 1958
EMPTY = {"At", "Fr"}                   # no first potential in the table
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def table(folder):
    with open(os.path.join(HERE, folder, "table-34.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows = table("extract")
    if rows != table("typed-again"):
        fault("the two typings differ")
    if [int(r["Z"]) for r in rows] != [*range(1, 58), *range(72, 90)]:
        fault("the elements are not 1 to 57 and 72 to 89")
    if {r["symbol"] for r in rows if not r["I"]} != EMPTY:
        fault("the empty places are not astatine and francium")
    for r in rows:
        if r["I"] and r["II"] and float(r["II"]) <= float(r["I"]):
            fault(f"{r['symbol']}: the second electron costs less than the first")
    first = {r["symbol"]: r["I"] for r in rows}
    for s, now in TODAY.items():
        off = now - float(first[s]) * FACTOR
        if (abs(off) > 0.0015) != (s in FAR):
            fault(f"{s}: {first[s]} volts of 1958 miss {now} eV of today by {off:.4f}")
    print(f"{len(rows)} elements, two typings the same; today is {100 * (FACTOR - 1):.3f} percent higher; far off: {sorted(FAR)}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    path = os.path.join(out, NAME)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[NAME]:
            fault(f"{NAME} is not the file that was read for this data set; compare the table by eye")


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
