"""Fetch the paper behind the data set palmitic-layer-1917 and check the numbers.

I. Langmuir, J. Am. Chem. Soc. 39, 1848 (1917), doi 10.1021/ja02254a006, scan at Zenodo, record 1429064.

usage:
  python3 -I fetch.py DIR       download the scan to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The points were read from the scan of page 1873 with the help of a program that looks for the small rings.
Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import os
import sys
import urllib.request

SOURCE = "article.pdf"
URL = "https://zenodo.org/records/1429064/files/article.pdf?download=1"
HERE = os.path.dirname(os.path.abspath(__file__))

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    curves = rows("curves.csv")
    if len(curves) != 38:
        fault(f"{len(curves)} points, not 38")
    for t in ("16", "45"):
        points = [(float(r["area_nm2_per_molecule"]), float(r["pressure_mN_per_m"])) for r in curves if r["t_C"] == t]
        if any(b[0] >= a[0] or b[1] <= a[1] for a, b in zip(points, points[1:])):
            fault(f"{t} degrees: the push does not grow all the way")
        print(f"{t} degrees: {len(points)} points from {points[0][0]} to {points[-1][0]} square nanometres")
    table = rows("table-1.csv")
    if len(table) != 9:
        fault(f"{len(table)} substances, not 9")
    acids = [float(r["area_nm2_per_molecule"]) for r in table[:3]]
    if not all(0.21 <= a <= 0.25 for a in acids):
        fault("the three acids do not have 0.21 to 0.25 square nanometres")
    if abs(float(table[3]["area_nm2_per_molecule"]) - 3 * acids[1]) > 1e-9:
        fault("the fat with three chains does not have three times the area")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (compatible; reader)"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, "rb") as f:
        found = hashlib.sha256(f.read()).hexdigest()
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if found != want[SOURCE]:
        fault("the scan is not the file of the first download")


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
