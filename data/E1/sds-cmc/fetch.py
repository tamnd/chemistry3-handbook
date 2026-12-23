#!/usr/bin/env python3
"""Where soap makes balls: critical micelle concentrations and one curve of the surface tension, from NSRDS-NBS 36.

usage:
  python3 -I fetch.py DIR       download the source to DIR and compare its checksum, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCES = {"nbsnsrds36.pdf": "https://nvlpubs.nist.gov/nistpubs/Legacy/NSRDS/nbsnsrds36.pdf"}
# The molar masses in g/mol from the atomic weights, to find a slip in the first or the third column.
CH2, SOAP = 14.027, 22.990 + 12.011 + 2 * 15.999
faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def line(pts):
    """The slope and the height at 0 of the straight line of least squares."""
    n = len(pts)
    mx, my = sum(x for x, _ in pts) / n, sum(y for _, y in pts) / n
    b = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    return b, my - b * mx


def check():
    rows = table("cmc")
    if len(rows) != 11:
        fault(f"{len(rows)} rows and not 11")
    for r in rows:
        n, m = int(r["carbons"]), float(r["molar_mass_g_per_mol"])
        # C(n)H(2n+1)OSO3Na, and C(n)H(2n-1)O2Na with the carbon of the head in n
        want = n * CH2 + 1.008 + 22.990 + 32.06 + 4 * 15.999 if r["head"] == "sulfate" else (n - 1) * CH2 + 1.008 + SOAP
        if abs(want - m) > 0.15:
            fault(f"{n} {r['head']}: molar mass {want:.1f}, and the row has {m}")
    for head, t in (("sulfate", "40"), ("soap", "25")):
        pts = [(int(r["carbons"]), math.log10(float(r["cmc_mol_per_L"]))) for r in rows if (r["head"], r["t_C"]) == (head, t)]
        b, a = line(pts)
        far = max(abs(y - a - b * x) for x, y in pts)
        print(f"{head} at {t} C: two more carbons divide the value by {10 ** (-2 * b):.2f}; largest distance {far:.3f} in log10")
        if not 3.5 < 10 ** (-2 * b) < 4.5 or far > 0.04:
            fault(f"{head}: the row is not even")
    curve = [(float(r["c_mmol_per_L"]), float(r["gamma_mN_per_m"])) for r in table("surface-tension")]
    b1, a1 = line([(math.log10(c), g) for c, g in curve if c < 7.8])
    b2, a2 = line([(math.log10(c), g) for c, g in curve if 9.5 < c < 25])
    c = 10 ** ((a2 - a1) / (b1 - b2))
    print(f"{len(curve)} circles; the two lines meet at {c:.2f} mmol/L and {a1 + b1 * math.log10(c):.1f} mN/m")
    if not 8.0 < c < 8.5:
        fault("the bend is not near 8.2 mmol/L")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in SOURCES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-23; compare the numbers by eye")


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
