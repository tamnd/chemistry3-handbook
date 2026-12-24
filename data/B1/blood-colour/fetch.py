"""Fetch the source of the data set blood-colour and check the numbers.

S. Prahl, "Tabulated Molar Extinction Coefficient for Hemoglobin in Water", Oregon Medical Laser Center, compiled from data of
W. B. Gratzer and N. Kollias. The page has the values from 250 to 1000 nm in steps of 2 nm; the extract has those from 450 to 750 nm.

usage:
  python3 -I fetch.py DIR           download the page to DIR, take the numbers, compare them with the extract, then check
  python3 -I fetch.py --check       check the numbers only, without the network
  python3 -I fetch.py --write DIR   the same as the first, and write the file of extract/

Date of the first download: 2026-12-24.
"""

import csv
import os
import re
import sys
import urllib.request

URL = "https://omlc.org/spectra/hemoglobin/summary.html"
PAGE = "prahl.html"
NAME = "coefficients.csv"
HERE = os.path.dirname(os.path.abspath(__file__))
HEAD = "wavelength_nm,with_oxygen_L_per_mol_cm,without_oxygen_L_per_mol_cm"
FIRST, LAST = 450, 750
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def take(path):
    with open(path, encoding="latin-1") as f:
        text = re.sub(r"<[^>]+>", " ", f.read())
    found = re.findall(r"^\s*(\d{3,4})\s+([\d.]+)\s+([\d.]+)\s*$", text, re.M)
    return "\n".join([HEAD] + [",".join(row) for row in found if FIRST <= int(row[0]) <= LAST]) + "\n"


def check():
    table = {int(r["wavelength_nm"]): tuple(float(r[k]) for k in HEAD.split(",")[1:]) for r in rows(NAME)}
    if sorted(table) != list(range(FIRST, LAST + 1, 2)):
        fault("the wavelengths do not go from 450 to 750 nm in steps of 2 nm")
    # with oxygen two hills in the green and yellow, without oxygen one hill between them; in the red the one without takes more
    green = {w: v for w, v in table.items() if 520 <= w <= 600}
    if max((v[0], w) for w, v in green.items() if w < 560)[1] != 542 or max((v[0], w) for w, v in green.items() if w > 560)[1] != 576:
        fault("the two hills with oxygen are not at 542 and 576 nm")
    if not 550 <= max((v[1], w) for w, v in green.items())[1] <= 560:
        fault("the hill without oxygen is not between 550 and 560 nm")
    ratio = table[660][1] / table[660][0]
    if abs(ratio - 10.1) > 0.05:
        fault(f"at 660 nm the ratio is {ratio:.2f}")
    print(f"{len(table)} wavelengths; at 660 nm blood without oxygen takes {ratio:.1f} times as much light")


def fetch(out, write):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PAGE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    text, there = take(path), os.path.join(HERE, "extract", NAME)
    if write:
        with open(there, "w", encoding="utf-8") as f:
            f.write(text)
    with open(there, encoding="utf-8") as f:
        if f.read() != text:
            fault("the extract is not what the page has")


def main(args):
    write = args[:1] == ["--write"]
    if write:
        args = args[1:]
    if len(args) != 1 or (write and args[0].startswith("-")):
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0], write)
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
