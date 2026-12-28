"""Fetch the source of the data set water-tension and check the numbers.

International Association for the Properties of Water and Steam, IAPWS R1-76(2014), Revised Release on Surface Tension of Ordinary Water
Substance.

usage:
  python3 -I fetch.py DIR       download the release to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The table holds columns 1 to 3 of Table 1 of the release. A program read them from the text of the PDF file. The last column is computed
here with the equation of the release, and no value may lie further from it than the uncertainty that the release states.
Date of the first download: 2026-12-28.
"""

import csv
import hashlib
import os
import sys
import urllib.request

URL = "https://iapws.org/technical-guidance/release/Surf-H2O.download"
SOURCE = "iapws-r1-76-2014.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))

faults = []


def fault(words):
    faults.append(words)
    print("fault:", words)


def gamma(t):
    """The surface tension of water in mN/m at the temperature t in °C."""
    tau = 1 - (t + 273.15) / 647.096
    return 235.8 * tau**1.256 * (1 - 0.625 * tau)


def check():
    with open(os.path.join(HERE, "extract", "tension.csv"), encoding="utf-8") as f:
        rows = [{k: float(v) for k, v in row.items()} for row in csv.DictReader(f)]
    for r in rows:
        if abs(gamma(r["t_C"]) - r["formula_mN_m"]) > 0.0051:
            fault(f"the equation does not give the last column at {r['t_C']} °C")
        if abs(r["gamma_mN_m"] - r["formula_mN_m"]) > r["uncertainty_mN_m"]:
            fault(f"the value at {r['t_C']} °C is further from the equation than its uncertainty")
    if len(rows) != 75:
        fault(f"{len(rows)} rows, and the release has 75")
    print(f"{len(rows)} rows, largest distance {max(abs(r['gamma_mN_m'] - r['formula_mN_m']) for r in rows):.2f} mN/m")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
    with urllib.request.urlopen(request, timeout=100) as answer:
        raw = answer.read()
    with open(os.path.join(out, SOURCE), "wb") as f:
        f.write(raw)
    if hashlib.sha256(raw).hexdigest() != want[SOURCE]:
        fault("the release is not the file that was read for this data set")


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
