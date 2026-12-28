#!/usr/bin/env python3
"""The friction of measured pipes, smooth and rough. The tables were read once from two reports, and nothing is fetched here.

usage:
  python fetch.py --check     compute the two last columns of extract/rough.csv again, and look at the order and the range of extract/smooth.csv
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
G = 980.665          # cm/s2, to turn gram-force into dyn
NEAR = 0.0125        # the largest difference in a logarithm that we let pass, about 3 percent
COUNTS = {"Oregon": 59, "Princeton": 26}


def rows(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def main(args):
    if args != ["--check"]:
        print(__doc__)
        return 2
    faults = []
    rough = rows("rough.csv")
    for i, r in enumerate(rough, 2):
        d, u = float(r["diameter_cm"]), float(r["speed_cm_s"])
        re = math.log10(u * d / float(r["kinematic_viscosity_cm2_s"]))
        fr = math.log10(100 * 2 * d * G * float(r["pressure_slope_gf_cm3"]) / u ** 2)
        if abs(re - float(r["log_reynolds"])) > NEAR or abs(fr - float(r["log_100_friction_factor"])) > NEAR:
            faults.append(f"rough.csv line {i}: the columns do not fit each other")
    smooth = rows("smooth.csv")
    for name, n in COUNTS.items():
        re = [float(r["reynolds"]) for r in smooth if r["set"] == name]
        if len(re) != n or re != sorted(re):
            faults.append(f"smooth.csv: {name} has {len(re)} rows, or they are not in order")
    for r in smooth:
        re, f = float(r["reynolds"]), float(r["friction_factor"])
        if re < 2000 and not 0.8 < f * re / 64 < 1.25:
            faults.append(f"smooth.csv: the point at Re {re} is far from 64/Re")
    for line in faults:
        print("fault:", line)
    if not faults:
        print(f"{len(rough)} rows of rough pipes fit themselves, and {len(smooth)} points of smooth pipes are in order")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
