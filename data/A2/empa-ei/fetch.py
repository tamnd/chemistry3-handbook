#!/usr/bin/env python3
"""28 electron ionization spectra of Empa from MassBank: get them, and check the copies.

usage:
  python3 -I fetch.py DIR       download the records to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the copies in extract/ only, without the network
"""

import hashlib
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
COMMIT = "a35b0885ace0b48a497650695c31893d10a3b032"
URL = "https://raw.githubusercontent.com/MassBank/MassBank-data/" + COMMIT + "/Empa_Air_Pollution/"
START = "MSBNK-Empa_Air_Pollution-EAP__"
H, C, N, O, ELECTRON = 1.00782503, 12.0, 14.00307400, 15.99491462, 0.00054858

# record, measured peak, computed ion, error in ppm as the book has it
IONS = [
    ("ACETALDEHYDE", 26.01599, 2 * C + 2 * H, 34),
    ("ACETALDEHYDE", 28.00645, 2 * N, 30),
    ("ACETALDEHYDE", 29.00321, C + H + O, 35),
    ("ACETALDEHYDE", 42.01073, 2 * C + 2 * H + O, 17),
    ("ACETALDEHYDE", 43.01845, 2 * C + 3 * H + O, 14),
    ("ACETALDEHYDE", 44.02619, 2 * C + 4 * H + O, 12),
    ("PROPANE", 27.02240, 2 * C + 3 * H, -20),
    ("PROPANE", 29.03818, 2 * C + 5 * H, -14),
    ("PROPANE", 39.02236, 3 * C + 3 * H, -15),
    ("PROPANE", 41.03797, 3 * C + 5 * H, -15),
    ("PROPANE", 43.05362, 3 * C + 7 * H, -14),
    ("PROPANE", 44.06131, 3 * C + 8 * H, -17),
]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def wanted():
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        return {name: value for value, name in (row.split() for row in f)}


def peaks(text):
    rows = text.split("PK$PEAK:")[1].splitlines()[1:]
    return [tuple(float(x) for x in row.split()) for row in rows if row.startswith("  ")]


def check():
    folder = os.path.join(HERE, "extract")
    records = {}
    for name in sorted(os.listdir(folder)):
        with open(os.path.join(folder, name), encoding="utf-8") as f:
            text = f.read()
        short = name[len(START):-4]
        records[short] = found = peaks(text)
        count = int(text.split("PK$NUM_PEAK:")[1].split()[0])
        if "\nLICENSE: CC BY\n" not in text or "ACCESSION: " + name[:-4] not in text:
            fault(f"{name}: the licence or the number is not as expected")
        if len(found) != count or max(p[2] for p in found) != 999:
            fault(f"{name}: the list of peaks is not complete")
    if len(records) != 28:
        fault("there are not 28 records")
    for short, measured, mass, error in IONS:
        if measured not in [p[0] for p in records[short]]:
            fault(f"{short}: no peak at {measured}")
        ion = round(mass - ELECTRON, 5)  # as in the table of the book
        if round((measured - ion) / ion * 1e6) != error:
            fault(f"{short}: the error at {measured} is not {error} ppm")
    print(f"{len(records)} records, {sum(map(len, records.values()))} peaks, {len(IONS)} errors in ppm")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    for name, value in wanted().items():
        if name.startswith("extract/"):
            continue
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != value:
                fault(f"{path} is not the file of 2026-12-23")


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
