"""Fetch the file of the data set co-lines and check the numbers.

The first eight lines of a turning CO molecule, from the file c028001.cat of the JPL Molecular Spectroscopy Catalog,
https://spec.jpl.nasa.gov/.

usage:
  python3 -I fetch.py DIR       download the file to DIR and compare the eight lines
  python3 -I fetch.py --check   check the numbers only, without the network

Date of the first download: 2026-12-23.
"""

import csv
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://spec.jpl.nasa.gov/ftp/pub/catalog/c028001.cat"

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def rows():
    with open(os.path.join(HERE, "extract", "co-lines.csv"), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    """The frequency over J + 1 lies on a straight line against (J + 1) squared, and the line gives the main result."""
    table = rows()
    if [(int(r["j_lower"]), int(r["j_upper"])) for r in table] != [(j, j + 1) for j in range(8)]:
        fault("the lines are not the eight steps from J = 0 to J = 8")
    x = [int(r["j_upper"]) ** 2 for r in table]
    y = [float(r["frequency_mhz"]) / int(r["j_upper"]) for r in table]
    mx, my = sum(x) / 8, sum(y) / 8
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sum((a - mx) ** 2 for a in x)
    start = my - slope * mx
    worst = max(abs(b - start - slope * a) for a, b in zip(x, y))
    if worst > 0.002:
        fault(f"a line lies {worst:.4f} MHz off")
    if abs(start / 2 - 57635.968) > 0.001 or abs(-slope / 4 - 0.18349) > 0.0001:
        fault(f"B {start / 2:.4f} MHz and D {-slope / 4:.5f} MHz")
    print(f"8 lines, B = {start / 2:.3f} MHz, D = {-slope / 4:.5f} MHz, largest distance from the line {worst:.4f} MHz")


def compare(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "c028001.cat")
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=120) as reply, open(path, "wb") as f:
            f.write(reply.read())
    # Fixed columns: frequency 13, uncertainty 8, ..., from column 55 the quantum numbers of the upper and the lower state.
    with open(path, encoding="ascii") as f:
        lines = [(int(s[55:57]), int(s[67:69]), float(s[:13]), float(s[13:21])) for s in f if s.strip()]
    here = [(int(r["j_upper"]), int(r["j_lower"]), float(r["frequency_mhz"]), float(r["uncertainty_mhz"])) for r in rows()]
    if lines[:8] != here:
        fault(f"the file has {lines[:8]}")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args != ["--check"]:
        compare(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
