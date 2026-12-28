#!/usr/bin/env python3
"""An invented switch with a bent and a straight form, and the mixture at which it comes to rest in light of one colour.

usage:
  python3 -I fetch.py DIR       nothing to download: the numbers are ours; checks them
  python3 -I fetch.py --check   the same

Two rates are set equal: straight to bent, eps_straight * yield_to_bent * (1 - x), and bent to straight, eps_bent * yield_to_straight * x.
The figures of P9 Chapter 9 import this file.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
OUT, BACK, DARK = 0.030, 0.00525, 0.010          # rate constants in 1/min at the strength 1 of the lamp, and in the dark


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def products(row):
    return float(row["eps_straight"]) * float(row["yield_to_bent"]), float(row["eps_bent"]) * float(row["yield_to_straight"])


def rest(row):
    a, b = products(row)
    return a / (a + b)


def share(row, t, start):
    """The share of the bent form at the time t, in units of 1 / (sum of the two products)."""
    return rest(row) + (start - rest(row)) * math.exp(-t)


def with_dark(strength):
    return OUT * strength / ((OUT + BACK) * strength + DARK)


def check():
    bad = 0
    for r in table("switch.csv"):
        a, b = products(r)
        x = 0.0                                   # a second way: small steps in time from the straight form
        for _ in range(20000):
            x += 0.001 / (a + b) * (a * (1 - x) - b * x)
        bad |= abs(x - rest(r)) > 1e-6
        print(f"{r['switch']} {r['colour_nm']}: products {a:g} and {b:g}, sum {a + b:g}, bent {100 * rest(r):.1f} percent")
    for r in table("lamp.csv"):
        bad |= abs(with_dark(float(r["strength"])) - float(r["share_bent"])) > 0.0006
    print("fault" if bad else "all good")
    return int(bad)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(check())
