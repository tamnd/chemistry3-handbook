"""Fetch the files of the data set co-line-strengths and check the numbers.

The first twelve lines of a turning CO molecule with their strengths, from the file c028001.cat of the JPL Molecular
Spectroscopy Catalog, https://spec.jpl.nasa.gov/, and the sums over states from its information page d028001.pdf.

usage:
  python3 -I fetch.py DIR       download the two files to DIR, compare the lines, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-24.

The checks:
  * the lower energies are those of a turning molecule that is stretched a little, B J(J+1) - D J^2(J+1)^2;
  * the sum over these levels gives each of the seven sums of the information page;
  * the logarithm of the strength, less three times the logarithm of J + 1, lies close to a straight line against the square
    of J + 1. Its slope gives a temperature of 293.6 K, though the catalog was computed for 300 K;
  * the reason for the difference: divide each strength by J + 1, by the frequency and by the difference of the two Boltzmann
    factors at 300 K. What is left should be the same for all lines. It falls by 2.9 percent from the first line to the last.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://spec.jpl.nasa.gov/ftp/pub/catalog/"
FILES = {"c028001.cat": BASE + "c028001.cat", "d028001.pdf": BASE + "doc/d028001.pdf"}
KELVIN = 1.438777                                      # K for one wave number
CM = 29979.2458                                        # MHz for one wave number
B, D = 57635.968 / CM, 0.18349 / CM                    # the constants of the turning CO molecule, per centimetre
faults = []


def near(what, got, want, tol):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def level(j):
    return B * j * (j + 1) - D * (j * (j + 1)) ** 2


def check():
    lines = rows("lines.csv")
    if [(r["j_lower"], r["j_upper"]) for r in lines] != [(j, j + 1) for j in range(12)]:
        faults.append("lines")
        print("fault: the lines are not the twelve steps from J = 0 to J = 12")
    for r in lines:
        near(f"the lower level of the line {r['j_lower']:g}", r["lower_energy_per_cm"], level(r["j_lower"]), 0.0003)
    for r in rows("sums.csv"):
        q = sum((2 * j + 1) * math.exp(-KELVIN * level(j) / r["T_K"]) for j in range(80))
        near(f"the sum at {r['T_K']:g} K", q / r["q"], 1, 0.00015)
    x = [r["j_upper"] ** 2 for r in lines]
    y = [r["log10_strength"] - 3 * math.log10(r["j_upper"]) for r in lines]
    mx, my = sum(x) / 12, sum(y) / 12
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    warm = -KELVIN * B * math.log10(math.e) / slope
    near("the temperature from the slope", warm, 293.6, 0.1)
    left = []
    for r in lines:
        low = r["lower_energy_per_cm"]
        gap = math.exp(-KELVIN * low / 300) - math.exp(-KELVIN * (low + r["frequency_mhz"] / CM) / 300)
        left.append(10 ** r["log10_strength"] / (r["j_upper"] * r["frequency_mhz"] * gap))
    near("what is left of the last line", left[-1] / left[0], 0.971, 0.001)
    print(f"slope {slope:.6f}, temperature {warm:.1f} K, what is left of the last line {left[-1] / left[0]:.4f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, url in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(url, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                faults.append("sum")
                print(f"fault: {name} is not the file that was read for this data set")
    # Fixed columns: frequency 13, uncertainty 8, strength 8, two more, lower energy 10; from column 55 the quantum numbers.
    with open(os.path.join(out, "c028001.cat"), encoding="ascii") as f:
        there = [tuple(float(p) for p in (s[67:69], s[55:57], s[:13], s[21:29], s[31:41])) for s in f if s.strip()][:12]
    if there != [tuple(r.values()) for r in rows("lines.csv")]:
        faults.append("file")
        print("fault: the lines of the file are not the lines of the data set")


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
