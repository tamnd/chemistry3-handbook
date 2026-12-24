"""Fetch the source of the data set hamer-dewane-1970 and check the numbers.

W. J. Hamer and H. J. DeWane, "Electrolytic Conductance and the Conductances of the Halogen Acids in Water",
NSRDS-NBS 33, National Bureau of Standards (1970).

usage:
  python3 -I fetch.py DIR       download the scan of the report to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The numbers are in the page image and in the text of the scan. The scan is there for a person who wants to compare. Date of
the first download: 2026-12-23.

The check: Table 12 of the report has an equation for each range of concentration, and Table 11 is computed from it. So each
row has to come out of the equation within its last digit.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

SOURCE = "electrolyticcond33hame.pdf"
URL = "https://archive.org/download/electrolyticcond33hame/" + SOURCE
HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT, S = 426.06, 158.63                                      # Table 12 at 25 degrees Celsius
# up to c: E, A, B, C, D of Lambda = limit - S c^(1/2) + E c log c + A c + B c^(3/2) + C c^2 + D c^(5/2)
RANGES = [(0.0051, 185.76, 747.385, -2095.71, 0, 0), (0.1, 0, 173.105, 43.5147, -345.464, 0),
          (3.0, 0, 221.501, -252.771, 115.606, -19.5824), (11.6, 0, 143.554, -116.628, 35.2535, -3.56231)]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def equation(c):
    e, a, b, x, y = next(r[1:] for r in RANGES if c <= r[0])
    return LIMIT - S * math.sqrt(c) + e * c * math.log10(c) + a * c + b * c**1.5 + x * c**2 + y * c**2.5


def check():
    rows = [(float(r["c_mol_L"]), float(r["Lambda_25C"])) for r in table("table-11")]
    if [c for c, _ in rows] != sorted(c for c, _ in rows) or len(rows) != 20:
        fault("the rows are not twenty rows in the order of the concentration")
    worst = 0
    for c, value in rows:
        off = value - equation(c)
        worst = max(worst, abs(off))
        if abs(off) > 0.11:
            fault(f"c = {c:g} mol/L: the table has {value}, and the equation gives {equation(c):.2f}")
    print(f"{len(rows)} rows; the equations of Table 12 give each of them within {worst:.2f}")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, SOURCE)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    if sha256(path) != want[SOURCE]:
        fault("the source is not the file that was read for this data set; compare the tables by eye")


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
