#!/usr/bin/env python3
"""The 576 solids ABX3 with which C. J. Bartel and others tested the tolerance factor in 2019, for M2, Chapter 13.

usage:
  python3 -I fetch.py DIR      download TableS1.csv to DIR (or use the file that is there) and compare it with extract/solids.csv
  python3 -I fetch.py --check  compute the factor of all solids and print the counts that the chapter uses, without the network

The tolerance factor is t = (r_A + r_X) / (sqrt 2 (r_B + r_X)). The limits 0.825 and 1.059 are the ones of the paper.
"""

import csv
import math
import os
import sys
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://raw.githubusercontent.com/CJBartel/perovskite-stability/master/TableS1.csv"
LOW, HIGH = 0.825, 1.059


def solids():
    with open(os.path.join(HERE, "extract", "solids.csv"), encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        a, b, x = (float(r[k]) for k in ("r_A_pm", "r_B_pm", "r_X_pm"))
        r["t"] = (a + x) / math.sqrt(2) / (b + x)
        r["yes"] = r["perovskite"] == "yes"
    return rows


def right(rows, low=LOW, high=HIGH):
    return sum((low < r["t"] < high) == r["yes"] for r in rows)


def check():
    rows = solids()
    faults = []
    if len(rows) != 576 or sum(r["yes"] for r in rows) != 313:
        faults.append("the number of solids or of perovskites is wrong")
    if right(rows) != 425:
        faults.append("the count of the limits of the paper is wrong")
    print("%d solids, %d perovskites" % (len(rows), sum(r["yes"] for r in rows)))
    print("limits %.3f and %.3f: right for %d" % (LOW, HIGH, right(rows)))
    print("tau below 4.18: right for %d" % sum((float(r["tau"]) < 4.18) == r["yes"] for r in rows))
    for x in ("O", "F", "Cl", "Br", "I"):
        s = [r for r in rows if r["X"] == x]
        print("  %-2s %3d solids, %3d perovskites, factor right for %3d, tau for %3d" % (
            x, len(s), sum(r["yes"] for r in s), right(s), sum((float(r["tau"]) < 4.18) == r["yes"] for r in s)))
    lab = [r for r in rows if r["X"] == "O" and r["A"] in ("Mg", "Ca", "Sr", "Ba") and r["B"] in ("Si", "Ge", "Ti", "Sn", "Zr", "Ce")]
    print("the lab: %d oxides, factor right for %d" % (len(lab), right(lab)))
    return faults


def compare(folder):
    path = os.path.join(folder, "TableS1.csv")
    if not os.path.exists(path):
        req = urllib.request.Request(URL, headers={"User-Agent": "chemistry3-handbook data script"})
        with urllib.request.urlopen(req, timeout=60) as r, open(path, "wb") as f:
            f.write(r.read())
    with open(path, encoding="utf-8") as f:
        theirs = {r["ABX3"]: r for r in csv.DictReader(f)}
    faults = []
    ours = {r["formula"]: r for r in solids()}
    if set(theirs) != set(ours):
        faults.append("the lists of formulas differ")
    for name in sorted(set(theirs) & set(ours)):
        t, o = theirs[name], ours[name]
        for k, m in (("rA (Ang)", "r_A_pm"), ("rB (Ang)", "r_B_pm"), ("rX (Ang)", "r_X_pm")):
            if abs(100 * float(t[k]) - float(o[m])) > 0.05:
                faults.append("%s: %s differs" % (name, m))
        if (float(t["exp_label"]) > 0) != o["yes"]:
            faults.append(name + ": the label differs")
    return faults


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    faults = check() if sys.argv[1] == "--check" else compare(sys.argv[1]) + check()
    for f in faults:
        print("FAULT", f)
    print("%d faults" % len(faults))
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
