"""Fetch the source of the data set bates-pinching-1949 and check the numbers.

R. G. Bates and G. D. Pinching, "Acidic dissociation constant of ammonium ion at 0 to 50 C, and the base strength of
ammonia", Journal of Research of the National Bureau of Standards 42, 419-430 (1949), doi:10.6028/jres.042.037.

usage:
  python3 -I fetch.py DIR       download the scan of the paper to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Table 3 is typed from the image of page 425. The scan is there for a person who wants to compare. Date of the first
download: 2026-12-22.

The checks, for each of the eleven rows:
  * Ka and Kb in the table are 10 to the power of minus the logarithm beside them;
  * -log Ka lies within 0.002 of the line of the authors (equation 18 with Table 4);
  * -log Kb is -log Kw - log Ka, with the ion product of water that the paper uses (equation 21);
and the line of ln Ka against 1/T gives the enthalpy of the paper, 52216 J/mol, within 0.3 kJ/mol.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDF = "jresv42n5p419_A1b.pdf"
URL = "https://nvlpubs.nist.gov/nistpubs/jres/42/" + PDF
HERE = os.path.dirname(os.path.abspath(__file__))
GAS = 8.314462618                                  # J/(mol K)
faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def line(xs, ys):
    """The slope of the straight line through the points and its standard error."""
    n = len(xs)
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    rest = sum((y - my - b * (x - mx)) ** 2 for x, y in zip(xs, ys))
    return b, math.sqrt(rest / (n - 2) / sxx)


def check():
    with open(os.path.join(HERE, "extract", "table-3.csv"), encoding="utf-8") as f:
        rows = [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]
    near("the number of rows", len(rows), 11, 0)
    for i, r in enumerate(rows):
        at, T = f"at {r['t_C']:g} C", r["t_C"] + 273.16     # the paper has 273.16
        near("the temperature " + at, r["t_C"], 5 * i, 0)
        near("Ka " + at, r["Ka_e10"], 10 ** (10 - r["pKa"]), 0.002 * r["Ka_e10"])
        near("Kb " + at, r["Kb_e5"], 10 ** (5 - r["pKb"]), 0.006)
        near("-log Ka " + at, r["pKa"], 2727.42 / T + 0.0973, 0.002)
        near("-log Kb " + at, r["pKb"], 4470.99 / T - 6.0875 + 0.017060 * T - r["pKa"], 0.0035)
    b, u = line([1 / (r["t_C"] + 273.15) for r in rows], [-r["pKa"] * math.log(10) for r in rows])
    near("the enthalpy, kJ/mol", -b * GAS / 1e3, 52.216, 0.3)
    print(f"{len(rows)} temperatures; the line of ln Ka against 1/T gives {-b * GAS / 1e3:.2f} kJ/mol "
          f"with the error {u * GAS / 1e3:.2f}")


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
