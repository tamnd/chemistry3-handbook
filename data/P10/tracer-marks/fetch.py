#!/usr/bin/env python3
"""Half-lives of nine marked atoms from the Live Chart of Nuclides, and what a count or a balance of atoms can find.

usage:
  python3 -I fetch.py DIR       nothing to download here: nine rows were typed from the service; checks the sums
  python3 -I fetch.py --check   the same

The figures of P10 Chapter 9 import this file.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
UNIT = {"s": 1.0, "min": 60.0, "h": 3600.0, "d": 86400.0, "y": 365.25 * 86400.0}
AVOGADRO = 6.02214076e23
C13 = 0.0107                      # share of carbon-13 in carbon of nature
BACKGROUND, MINUTES, SEEN = 2.0, 1000.0, 0.30     # counts per minute, minutes, share of the decays that is counted: our choice
STEP = 1e-3                       # a rise of the carbon-13 by one part in a thousand of itself: our choice


def table(name="half-lives.csv"):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def seconds(mark):
    r = next(r for r in table() if r["mark"] == mark)
    return float(r["half_life"]) * UNIT[r["unit"]]


def left(mark, t):
    """The share that is still there after t seconds."""
    return 0.5 ** (t / seconds(mark))


def gone(mark, t):
    return -math.expm1(-math.log(2) * t / seconds(mark))


def atoms(mark, activity):
    """The number of atoms behind an activity in Bq."""
    return activity * seconds(mark) / math.log(2)


def found_counts():
    """The net count that is found nearly always beside the background (Currie)."""
    return 2.71 + 4.65 * math.sqrt(BACKGROUND * MINUTES)


def smallest(mark):
    """The smallest number of atoms, at the start of the count, that a counter finds."""
    return found_counts() / SEEN / gone(mark, 60 * MINUTES)


def weighed(milligrams=1.0):
    """The number of extra carbon-13 atoms that make a rise of STEP in so many milligrams of carbon."""
    return milligrams * 1e-3 / 12.011 * AVOGADRO * C13 * STEP


def check():
    bad = 0
    for r in table():
        m = r["mark"]
        n = atoms(m, 1000.0)
        steps = 200000                         # a second way: the day in small steps
        h, live = 86400.0 / steps, n
        rate = math.log(2) / seconds(m)
        for _ in range(steps):
            live *= 1 - rate * h + (rate * h) ** 2 / 2
        day = n * gone(m, 86400.0)
        bad |= abs((n - live) / day - 1) > 1e-3
        print(f"{m:7s} 1 kBq: {n:.3g} atoms, {day:.3g} decay in a day, left {100 * left(m, 86400.0):.4g} percent; found from {smallest(m):.2g} atoms")
    print(f"net count that is found: {found_counts():.0f}; extra carbon-13 in 1 mg of carbon: {weighed():.2g}")
    print("fault" if bad else "all good")
    return int(bad)


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(check())
