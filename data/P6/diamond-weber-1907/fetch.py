#!/usr/bin/env python3
"""Fetch the source of the data set diamond-weber-1907 and check the numbers.

A. Einstein, "Die Plancksche Theorie der Strahlung und die Theorie der spezifischen Waerme", Annalen der Physik 327
(fourth series, volume 22), 180-190 (1907), doi:10.1002/andp.19063270110. The table stands on page 190.

usage:
  python3 -I fetch.py DIR       download the scan of the volume (34 MB) to DIR and check it, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The table is typed from the image of page 190, which is page 200 of the file. Date of the download: 2026-12-24.

The checks:
  * the two typings are the same;
  * the last column is T / theta with one theta for all lines, up to the last digit. The line of 879.7 K has a printing
    error, 9.6638 in place of 0.6638;
  * the curve of one step gives 1.838 cal/(mol K) at x = 0.25, the line from which the author took his one number;
  * the best single step for the twelve heats, and the two models at the twelve temperatures.
"""

import csv
import hashlib
import math
import os
import sys
import urllib.request

PDF = "annalen-327.pdf"
URL = "https://archive.org/download/sim_annalen-der-physik_1907_22_1/sim_annalen-der-physik_1907_22_1.pdf"
HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.31446262
CALORIE = 4.184                                    # J
faults = []


def near(what, got, want, tol, quiet=True):
    if not abs(got - want) <= tol:
        faults.append(what)
        print(f"fault: {what}: {got:.6g}, want {want:.6g} within {tol:g}")
    elif not quiet:
        print(f"{what}: {got:.6g}")


def read(folder):
    with open(os.path.join(HERE, folder, "table-page-190.csv"), encoding="utf-8") as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def one_step(x):
    """The heat capacity of one shaking with the step x = theta/T, in units of k."""
    return x * x * math.exp(x) / (math.exp(x) - 1) ** 2


def miss(theta, rows):
    return sum((3 * R * one_step(theta / r["T_K"]) - r["c_cal_per_mol_K"] * CALORIE) ** 2 for r in rows)


def check():
    rows = read("extract")
    if rows != read("typed-again"):
        faults.append("typing")
        print("fault: the two typings are not the same")
    near("the number of lines", len(rows), 12, 0)
    for r in rows:
        x = r["x_printed"] - (9 if r["T_K"] == 879.7 else 0)
        near(f"x at {r['T_K']} K", x, r["T_K"] / 1325.2, 2.5e-4)
    near("3R of the author at x = 0.25", 5.94 * one_step(4), 1.838, 0.04)
    best = min(range(1000, 1700), key=lambda t: miss(t, rows))
    near("the best single step in K", best, 1296, 1, False)
    near("the mean miss in J/(K mol)", math.sqrt(miss(best, rows) / 12), 0.50, 0.01, False)


def fetch(out):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, PDF)
    if not os.path.exists(path):
        request = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook-fetch"})
        with urllib.request.urlopen(request, timeout=900) as r, open(path, "wb") as f:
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
