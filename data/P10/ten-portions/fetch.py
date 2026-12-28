#!/usr/bin/env python3
"""Ten invented portions of a solid with the counts of two invented activities, for the lab "One careful sentence" of volume P10.

usage:
  python3 -I fetch.py --check     make the ten rows again from the fixed seed and compare them with extract/portions.csv, without the network
  python3 -I fetch.py --write     write extract/portions.csv
"""

import io
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "extract", "portions.csv")
SEED = 1939
KNOWN = 8000  # counts of the known activity K that all ten portions share, for 1 g in each
UNKNOWN = 600  # counts of the unknown activity X for each gram
ODD = 7  # the portion whose mass is written down a fifth too small


def counts(r, mean):
    """A random count with this mean: Poisson, and for more than 50 the bell curve in its place."""
    if mean > 50:
        return max(0, round(r.gauss(mean, math.sqrt(mean))))
    limit, k, p = math.exp(-mean), 0, 1.0
    while True:
        p *= r.random()
        if p < limit:
            return k
        k += 1


def table():
    r = random.Random(SEED)
    out = io.StringIO()
    out.write("portion,mass_g,counts_k,counts_x\n")
    for i in range(10):
        mass = round(r.uniform(0.85, 1.15), 2)
        share = (1 - i / 10) ** 3 - (1 - (i + 1) / 10) ** 3
        k, x = counts(r, KNOWN * share * mass), counts(r, UNKNOWN * mass)
        written = round(mass * (0.8 if i + 1 == ODD else 1), 2)
        out.write(f"{i + 1},{written:.2f},{k},{x}\n")
    return out.getvalue()


def main(what):
    if what == "--write":
        with open(FILE, "w", encoding="utf-8", newline="") as f:
            f.write(table())
        return 0
    with open(FILE, encoding="utf-8", newline="") as f:
        same = f.read() == table()
    print("the same" if same else "extract/portions.csv is not what the program gives")
    return 0 if same else 1


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("--check", "--write"):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
