#!/usr/bin/env python3
"""Eight runs of a hydrogenation, computed from the rate law of Chapter 10 of I3, with small errors.

usage:
  python3 -I fetch.py            compute and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the file of extract/

The model: nearly all rhodium waits as a complex W. One phosphine P leaves it and one alkene S comes, W + S <-> A + P, and this is fast.
Then A makes product. So the share of A is 1 / (1 + Q P / S). All amounts are multiples of those of the first run, and Q = 9 is chosen.
The rate is the share of A times the rhodium, divided by the rate of the first run without its error. Hydrogen does not occur in the law.
The errors come from a normal distribution with a width of 2 percent and a fixed seed. Nothing here was measured.
The program needs no network and no other package.
"""

import csv
import io
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FILE = os.path.join(HERE, "extract", "runs.csv")
Q = 9.0
WIDTH = 0.02
SEED = 1977
# run: rhodium, hydrogen, alkene, phosphine
RUNS = [(1, 1, 1, 1), (2, 1, 1, 1), (1, 2, 1, 1), (1, 1, 2, 1), (1, 1, 1, 2), (1, 1, 1, 4), (1, 1, 2, 2), (1, 2, 4, 1)]


def law(rh, h2, s, p):
    return rh / (1 + Q * p / s)


def table():
    rng = random.Random(SEED)
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["run", "rhodium", "hydrogen", "alkene", "phosphine", "rate"])
    base = law(1, 1, 1, 1)
    for i, r in enumerate(RUNS, 1):
        w.writerow([i, *r, f"{law(*r) / base * (1 + rng.gauss(0, WIDTH)):.2f}"])
    return out.getvalue()


def main():
    text = table()
    if "--write" in sys.argv:
        with open(FILE, "w", encoding="utf-8") as f:
            f.write(text)
    with open(FILE, encoding="utf-8") as f:
        same = f.read() == text
    print(text, end="")
    print("extract/runs.csv is the same" if same else "extract/runs.csv is DIFFERENT")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
