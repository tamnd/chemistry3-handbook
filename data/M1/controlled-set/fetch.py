#!/usr/bin/env python3
"""Six samples of one controlled growth (Nguyen and others 2018): check the typed numbers.

usage:
  python3 -I fetch.py --check   check the numbers, without the network

There is no download: the numbers stand in one table of an open page, and the page changes its bytes with each call.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
MONOMER, AGENT = 200.35, 221.34  # g/mol, from the formulas C10H20O2Si and C11H11NS2


def table(folder):
    with open(os.path.join(HERE, folder, "runs.csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def check():
    rows, faults = table("extract"), []
    if rows != table("typed-again"):
        faults.append("the two typings are not the same")
    if len(rows) != 6:
        faults.append(f"{len(rows)} rows and not 6")
    points = []
    for r in rows:
        units = float(r["monomers_per_agent"]) * float(r["conversion_percent"]) / 100
        expected, measured = units * MONOMER + AGENT, float(r["mn_measured_g_per_mol"])
        chains = units / ((measured - AGENT) / MONOMER)
        points.append((float(r["starter_per_agent"]), chains))
        print("entry {}: {:.1f} units, expected {:.0f} g/mol, measured {:.0f}, ratio {:.2f}, chains for each agent {:.2f}".format(
            r["entry"], units, expected, measured, measured / expected, chains))
        if not 0.8 < measured / expected < 1.1:
            faults.append(f"entry {r['entry']}: the ratio is {measured / expected:.2f}")
    n = len(points)
    a, b = sum(p for p, _ in points) / n, sum(q for _, q in points) / n
    slope = sum((p - a) * (q - b) for p, q in points) / sum((p - a) ** 2 for p, _ in points)
    print(f"straight line: chains for each agent = {b - slope * a:.2f} + {slope:.2f} x (starter for each agent)")
    for f in faults:
        print("fault:", f)
    return faults


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(1 if check() else 0)
