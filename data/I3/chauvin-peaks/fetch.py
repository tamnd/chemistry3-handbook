#!/usr/bin/env python3
"""Three runs of cyclopentene with pent-2-ene: amounts typed from a figure of Chauvin's Nobel lecture, their shares, and what two paths foretell.

usage:
  python3 -I fetch.py            compute the shares and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

The numbers in PRINTED stand in Figure 4, on page 183 of the lecture. They are amounts relative to each other.
The path half by half foretells one half for the middle chain at any time. For the path pair by pair with x, the part of the pentene
that has changed, and u = 1 - 2 x, the middle share is 1/2 + (u - u^2) / (2 ln(1/u)). A game of chance with a fixed seed checks the formula.
The program needs no network and no other package.
"""

import csv
import io
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# run, minutes, helper of the tungsten compound, number of rings: the three amounts, lower, middle and upper chain
PRINTED = [
    ("7 min", 7, "tin", [(0, 9.3, 58, 8.8), (1, 4.5, 9.5, 4.3), (2, 2.0, 4.3, 2.0), (3, 1.0, 2.8, 1)]),
    ("14 min", 14, "tin", [(0, 18.7, 31.3, 17.7), (1, 8.1, 18.1, 8.2), (2, 3.6, 6.9, 3.4), (3, 1.5, 3.0, 1.5), (4, 0.8, 1.6, 0.7)]),
    ("24 h", 1440, "aluminium", [(1, 16.8, 36.8, 16.8), (2, 8.9, 18.5, 8.6), (3, 5.0, 8.7, 4.9)]),
]
SEED = 1971


def pair_path(x):
    if x <= 0:
        return 1.0
    if x >= 0.5:
        return 0.5
    u = 1 - 2 * x
    return 0.5 + (u - u * u) / (2 * math.log(1 / u))


def game(x, chains=200000):
    """The same share from single chains: a time of birth, and an exchange of each end at random."""
    rng = random.Random(SEED)
    t = -math.log(1 - 2 * x)
    middle = 0
    for _ in range(chains):
        s = rng.random() * t
        ends = [0, 1]
        if rng.random() > math.exp(-s):
            ends = [rng.randrange(2), rng.randrange(2)]
        for i in (0, 1):
            if rng.random() > math.exp(-(t - s)):
                ends[i] = rng.randrange(2)
        middle += ends[0] != ends[1]
    return middle / chains


def write(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def files():
    amounts = [["run", "minutes", "helper", "rings", "carbon_middle", "lower", "middle", "upper", "sum", "lower_percent", "middle_percent", "upper_percent"]]
    for run, minutes, helper, groups in PRINTED:
        for rings, a, b, c in groups:
            s = a + b + c
            amounts.append([run, minutes, helper, rings, 5 + 5 * rings, a, b, c, f"{s:.1f}", *(f"{100 * v / s:.1f}" for v in (a, b, c))])
    paths = [["changed_percent", "pair_by_pair_middle_percent", "half_by_half_middle_percent", "game_pair_by_pair"]]
    for x in (0, 5, 10, 15, 20, 24, 25, 30, 35, 40, 45, 49, 50):
        paths.append([x, f"{100 * pair_path(x / 100):.1f}", "50.0", f"{100 * game(x / 100):.1f}" if 0 < x < 50 else ""])
    return {"amounts.csv": write(amounts), "paths.csv": write(paths)}


def main():
    good = True
    for name, text in files().items():
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text)
        with open(path, encoding="utf-8") as f:
            same = f.read() == text
        good = good and same
        print(text, end="")
        print(f"extract/{name} is " + ("the same" if same else "DIFFERENT"))
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
