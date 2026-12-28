#!/usr/bin/env python3
"""Two sets of runs for a step with a waiting intermediate, computed from the rate law of Chapter 8 of I3 with small errors added.

usage:
  python3 -I fetch.py            compute both sets and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

    M <-> I (k1 to the right, k-1 back),  I + L -> product (k2),  L in large excess

First way: the steady state gives k_obs = k1 [L] / (k-1/k2 + [L]).
Second way: the two equations are solved without that assumption. The slow one of the two rates of decay is a root of a quadratic equation. Both
ways agree within 0.1 percent for these constants.
Then each value gets an error: a number from a normal distribution with a spread of 3 percent, from a fixed start of the chance numbers.
Nobody measured these runs. The program needs no network and no other package.
"""

import csv
import io
import math
import os
import random
import sys
from statistics import NormalDist

HERE = os.path.dirname(os.path.abspath(__file__))
SPREAD = 0.03
# name of the set: k1 in 1/s, k-1 in 1/s, k2 in L/(mol s), start of the chance numbers, concentrations of L in mol/L
SETS = {"lab": (10.0e-4, 2.0, 10.0, 8, (0.05, 0.10, 0.20, 0.40, 0.80, 1.60)),
        "problem": (6.0e-4, 0.6, 12.0, 2, (0.01, 0.02, 0.05, 0.10, 0.20, 0.50))}


def steady(k1, back, k2, x):
    return k1 * x / (back / k2 + x)


def whole(k1, back, k2, x):
    """The slow rate of decay of M and I together, with nothing left out."""
    s, p = k1 + back + k2 * x, k1 * k2 * x
    return 2 * p / (s + math.sqrt(s * s - 4 * p))


def runs():
    rows = []
    for name, (k1, back, k2, start, xs) in SETS.items():
        chance = random.Random(start)
        for x in xs:
            a, b = steady(k1, back, k2, x), whole(k1, back, k2, x)
            assert abs(a / b - 1) < 1e-3, (name, x, a, b)
            error = SPREAD * NormalDist().inv_cdf(chance.random())
            rows.append((name, f"{x:.2f}", f"{1e4 * a:.4f}", f"{100 * error:.2f}", f"{1e4 * a * (1 + error):.2f}"))
    return rows


def line(rows, name):
    """The straight line of 1/k against 1/[L] by least squares. Gives the ceiling in 1e-4/s and k-1/k2 in mol/L."""
    pts = [(1 / float(r[1]), 1 / float(r[4])) for r in rows if r[0] == name]
    n = len(pts)
    mx, my = sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n
    slope = sum((x - mx) * (y - my) for x, y in pts) / sum((x - mx) ** 2 for x, _ in pts)
    top = my - slope * mx
    return 1 / top, slope / top


def table(head, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return out.getvalue()


def main():
    rows = runs()
    text = table(("set", "L_mol_per_L", "k_steady_1e-4_per_s", "error_percent", "k_obs_1e-4_per_s"), rows)
    path = os.path.join(HERE, "extract", "runs.csv")
    if "--write" in sys.argv:
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    with open(path, encoding="utf-8") as f:
        if f.read() != text:
            sys.exit("extract/runs.csv differs from the computed table")
    for name in SETS:
        top, half = line(rows, name)
        print(f"{name}: ceiling {top:.2f}e-4 1/s, half of it at {half:.3f} mol/L")
    print("runs.csv: ok")


if __name__ == "__main__":
    main()
