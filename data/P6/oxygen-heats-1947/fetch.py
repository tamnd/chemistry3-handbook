"""Fetch the source of the data set oxygen-heats-1947 and check the numbers.

P. F. Wacker, R. K. Cheney and R. B. Scott, "Heat Capacities of Gaseous Oxygen, Isobutane, and 1-Butene from -30 to
+90 C", Journal of Research of the National Bureau of Standards 38, 651-659 (1947), doi:10.6028/jres.038.046.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Table 2 is typed from the image of page 655. The scan is there for a person who wants to compare. Date of the first
download: 2026-12-24.

The checks:
  * the two typings are the same;
  * the larger gap between a reduced value and the value from spectra is 0.065, 0.023 and 0.111 percent. The paper says
    0.04, 0.02 and 0.11 on page 655. The first number does not follow from the printed table: there the two values lie
    0.065 and 0.050 percent off. We read the digits again on the image, and they are as typed. We do not know the reason;
  * the mean less 7/2 R is the heat capacity of two states with the gap of 2239 K within 0.0025 R at each temperature.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDF = "jresv38n6p651_A1b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/jres/38/" + PDF
HERE = os.path.dirname(os.path.abspath(__file__))
GAS = 1.98714                                      # cal/(mol K), the value of the paper
GAP = 2239.0                                       # K, the first step of O2, from the WebBook of NIST
faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def read(folder):
    with open(os.path.join(HERE, folder, "table-2.csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def check():
    rows = read("extract")
    if rows != read("typed-again"):
        faults.append("typing")
        print("fault: the two typings are not the same")
    near("the number of rows", len(rows), 3, 0)
    for r, agree in zip(rows, (0.065, 0.023, 0.111)):
        at, T = f"at {r['t_C']:g} C", r["t_C"] + 273.15
        both = (r["cp0_meyers"], r["cp0_beattie_bridgeman"])
        mean = sum(both) / 2
        worst = max(abs(c / r["cp0_spectra"] - 1) for c in both) * 100
        near("the gap to the spectra in percent " + at, worst, agree, 0.001)
        x = GAP / T
        two = x * x * math.exp(x) / (math.exp(x) + 1) ** 2
        near("the part above 7/2 R " + at, mean / GAS - 3.5, two, 0.0025)
        print(f"{at}: above 7/2 R {mean / GAS - 3.5:.4f} R, two states {two:.4f} R")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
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
