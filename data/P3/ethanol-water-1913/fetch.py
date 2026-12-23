"""Fetch the source of the data set ethanol-water-1913 and check the numbers.

N. S. Osborne, E. C. McKelvy and H. W. Bearce, "Density and thermal expansion of ethyl alcohol and of its mixtures
with water", Bulletin of the Bureau of Standards 9, 327-474 (1913), doi:10.6028/bulletin.215.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Table XLIX is typed from pages 424 and 425, column 20 C. The scan is there for a person who wants to compare. Date of
the first download: 2026-12-23.

The checks:
  * 101 rows, 0 to 100 percent by weight in steps of 1;
  * the density falls in each step, and its third differences stay within 5 units of the fifth decimal, so that no
    row has a wrong digit larger than that;
  * the two typings are the same;
  * 500 mL of water and 500 mL of alcohol give 965 mL.
"""

import csv
import hashlib
import os
import sys
import urllib.request

PDF = "nbsbulletinv9n3p327_A2b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/bulletin/09/" + PDF
HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def rows(folder):
    with open(os.path.join(HERE, folder, "table-49.csv"), encoding="utf-8") as f:
        return [(int(r["percent_by_weight"]), float(r["density_20C"])) for r in csv.DictReader(f)]


def check():
    table = rows("extract")
    near("the number of rows", len(table), 101, 0)
    for i, (w, _) in enumerate(table):
        near(f"the percent in row {i}", w, i, 0)
    if table != rows("typed-again"):
        faults.append("typings")
        print("fault: the two typings differ")
    d = [round(rho * 1e5) for _, rho in table]
    for order in (1, 2, 3):
        d = [b - a for a, b in zip(d, d[1:])]
        if order == 1 and max(d) >= 0:
            faults.append("falls")
            print("fault: the density does not fall in each step")
    near("the largest third difference", max(abs(v) for v in d), 0, 5)
    rho = dict(table)
    water, alcohol = 500 * rho[0], 500 * rho[100]
    w = 100 * alcohol / (water + alcohol)
    lo = int(w)
    mixed = rho[lo] + (w - lo) * (rho[lo + 1] - rho[lo])
    volume = (water + alcohol) / mixed
    near("the volume from 500 mL and 500 mL", volume, 964.7, 0.1)
    print(f"{len(table)} rows; 500 mL and 500 mL are {w:.2f} percent by weight and give {volume:.1f} mL")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    with open(path, "rb") as f:
        if hashlib.sha256(f.read()).hexdigest() != want[PDF]:
            faults.append("sum")
            print("fault: the scan is not the file that was read for this data set; compare the table by eye")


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
