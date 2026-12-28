#!/usr/bin/env python3
"""Eight runs of a carbonylation with rhodium and eight with iridium, computed from the two rate laws of Chapter 11 of I3, with small errors.

usage:
  python3 -I fetch.py            compute and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the two files of extract/

Rhodium: the rate is the rhodium times the iodomethane.
Iridium: B and T stand in a balance, T / B = x = X0 * CO / iodide. Methyl moves with the constant 1 in B and 700 in T.
So the rate is the iridium times (1 + 700 x) / (1 + x), divided by the value of the first run. X0 = 0.01 is chosen.
A helper halves the free iodide. That is chosen, too.
All amounts are multiples of those of the first run. The errors come from a normal distribution with a width of 2 percent and a fixed seed.
Nothing here was measured. The program needs no network and no other package.
"""

import csv
import io
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
X0 = 0.01
FASTER = 700.0
WIDTH = 0.02
SEED = 1970
# run: metal, iodomethane, carbon monoxide, iodide, helper (0 no, 1 yes)
RUNS = [(1, 1, 1, 1, 0), (2, 1, 1, 1, 0), (1, 2, 1, 1, 0), (1, 1, 2, 1, 0), (1, 1, 1, 2, 0), (1, 1, 1, 4, 0), (1, 1, 1, 1, 1), (1, 2, 4, 2, 0)]


def rhodium(m, mei, co, iodide, helper):
    return m * mei


def iridium(m, mei, co, iodide, helper):
    x = X0 * co / (iodide * (0.5 if helper else 1))
    return m * (1 + FASTER * x) / (1 + x)


def tables():
    rng = random.Random(SEED)
    out = {}
    for name, law in (("rhodium", rhodium), ("iridium", iridium)):
        text = io.StringIO()
        w = csv.writer(text, lineterminator="\n")
        w.writerow(["run", "metal", "iodomethane", "carbon_monoxide", "iodide", "helper", "rate"])
        base = law(*RUNS[0])
        for i, r in enumerate(RUNS, 1):
            w.writerow([i, *r, f"{law(*r) / base * (1 + rng.gauss(0, WIDTH)):.2f}"])
        out[name + ".csv"] = text.getvalue()
    return out


def main():
    bad = 0
    for name, text in tables().items():
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
            same = f.read() == text
        print(name, "is the same" if same else "is DIFFERENT")
        print(text, end="")
        bad += not same
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
