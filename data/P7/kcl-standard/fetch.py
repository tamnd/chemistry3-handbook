"""Fetch the source of the data set kcl-standard and check the numbers.

R. H. Shreiner and K. W. Pratt, "Primary Standards and Standard Reference Materials for Electrolytic Conductivity", NIST
Special Publication 260-142, 2004 edition.

usage:
  python3 -I fetch.py DIR       download the report to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The report is a text file and not a scan, and a program took the numbers from it. Date of the first download: 2026-12-23.

The check: Table 5 of the report has a polynomial in the temperature for each solution. Each number of Table 4 has to come
out of it.
"""

import csv
import hashlib
import os
import sys
import urllib.request

SOURCE = "260-142-2ndVersion.pdf"
URL = "https://www.nist.gov/system/files/documents/srm/" + SOURCE
HERE = os.path.dirname(os.path.abspath(__file__))
# Table 5: a, b, c, d of kappa = a + b t + c t^2 + d t^3, in S/m, with t in degrees Celsius
FIT = {"m0.01_uS_cm": (0.0772921, 2.30846e-3, 1.07715e-5, -5.84094e-8),
       "m0.1_uS_cm": (0.711685, 2.09002e-2, 8.99144e-5, -5.07124e-7),
       "m1_uS_cm": (6.34882, 1.67913e-1, 6.00781e-4, -3.83702e-6)}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    count, worst = 0, 0
    for r in table("table-4"):
        t = float(r["t_C"])
        for name, k in FIT.items():
            value = 1e4 * sum(a * t**n for n, a in enumerate(k))          # 1 S/m = 10 000 uS/cm
            off = float(r[name]) / value - 1
            worst, count = max(worst, abs(off)), count + 1
            if abs(off) > 1.5e-4:
                fault(f"{t:g} C, {name}: the table has {r[name]}, and the polynomial gives {value:.6g}")
    if count != 33:
        fault(f"{count} numbers and not 33")
    print(f"{count} conductivities; the polynomials of Table 5 give each within {100 * worst:.4f} percent")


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
