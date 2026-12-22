"""Fetch the two sources of the data set iapws-ice-water, check the numbers, and compute the table of the ice.

International Association for the Properties of Water and Steam (IAPWS):
  R10-06(2009)   Revised Release on the Equation of State 2006 for H2O Ice Ih
  SR1-86(1992)   Revised Supplementary Release on Saturation Properties of Ordinary Water Substance

usage:
  python3 -I fetch.py DIR       download the two releases to DIR and check them, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network
  python3 -I fetch.py --write   write extract/ice-heat-capacity.csv again from the coefficients

The coefficients are typed from the page images. The program puts them into the formulas of the releases, at normal
pressure for the ice, and compares the results with the check values that the releases print.
Date of the first download: 2026-12-22.
"""

import cmath
import csv
import hashlib
import math
import os
import sys
import urllib.request

URL = "https://iapws.org/technical-guidance/release/{}.download"
FILES = {"iapws-r10-06-2009.pdf": "Ice-2009", "iapws-sr1-86-1992.pdf": "Supp-sat"}
HERE = os.path.dirname(os.path.abspath(__file__))
M = 18.015268e-3                                        # kg/mol, water
T_T = 273.16                                            # K, the triple point, in the formula of the ice
T_C, P_C = 647.096, 22.064e6                            # K and Pa, the critical point, in the formula of the vapour
GRID = [*range(0, 280, 10), 273.15]                     # K, the rows of the table

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


ICE = {row["symbol"]: complex(float(row["real"]), 0 if row["imaginary"] == "nan" else float(row["imaginary"])) for row in read("ice-coefficients.csv")}
VAPOUR = [(float(row["value"]), float(row["exponent"])) for row in read("vapour-pressure-coefficients.csv")]
PAIRS = ((ICE["r1"], ICE["t1"]), (ICE["r20"], ICE["t2"]))


def cp(t):
    """The heat capacity of ice at normal pressure, J/(kg K): -T times the second derivative of equation (1)."""
    x = t / T_T
    return -x * sum(r * (1 / (z - x) + 1 / (z + x) - 2 / z) for r, z in PAIRS).real if t else 0.0


def s(t, zero="s0_absolute"):
    """The entropy of ice at normal pressure, J/(kg K). `zero` chooses the entropy at 0 K."""
    x = t / T_T
    return ICE[zero].real - sum(r * (cmath.log(z + x) - cmath.log(z - x) - 2 * x / z) for r, z in PAIRS).real


def p(t):
    """The vapour pressure of water, Pa."""
    x = 1 - t / T_C
    return P_C * math.exp(T_C / t * sum(a * x ** e for a, e in VAPOUR))


def document():
    lines = ["T_K,cp_J_per_kg_K,Cp_J_per_mol_K"]
    lines += [f"{t},{cp(t):.2f},{cp(t) * M:.3f}" for t in GRID]
    return "\n".join(lines) + "\n"


def check():
    compute = {"cp": cp, "s": lambda t: s(t, "s0_iapws95"), "p": p}
    rows = read("check-values.csv")
    for row in rows:
        want = float(row["value"])
        got = compute[row["quantity"]](float(row["T_K"]))
        if abs(got / want - 1) > (1e-6 if row["quantity"] == "p" else 1e-11):
            fault(f"{row['quantity']} at {row['T_K']} K is {got}, and {row['release']} has {want}")
    with open(os.path.join(HERE, "extract", "ice-heat-capacity.csv"), encoding="utf-8") as f:
        if f.read() != document():
            fault("extract/ice-heat-capacity.csv is not what the coefficients give; run fetch.py --write")
    print(f"{len(rows)} check values of the releases and {len(GRID)} rows of the table compared, {len(faults)} faults")


def sha256(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, page in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(URL.format(page), headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=300) as r, open(path, "wb") as f:
                f.write(r.read())
        if sha256(path) != want[name]:
            fault(f"{name} is not the file that was read for this data set; compare the values by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] == "--write":
        with open(os.path.join(HERE, "extract", "ice-heat-capacity.csv"), "w", encoding="utf-8") as f:
            f.write(document())
        return 0
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
