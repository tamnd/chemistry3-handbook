#!/usr/bin/env python3
"""Two hundred invented photons on a sheet of 10 by 10 squares, and how the counts on spots of 1, 4 and 25 squares scatter.

usage:
  python3 -I fetch.py DIR       nothing to download: the numbers are ours; writes the three tables again
  python3 -I fetch.py --check   compares the tables with the program and changes nothing

Each photon gets a row and a column by chance (Python's `random`, seed 13). The seed was the first one we tried, after the number of the chapter.
"""

import csv
import io
import math
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SIDE, PHOTONS, SEED = 10, 200, 13


def photons(seed=SEED):
    r = random.Random(seed)
    return [(r.randrange(SIDE), r.randrange(SIDE)) for _ in range(PHOTONS)]


def grid(shots):
    g = [[0] * SIDE for _ in range(SIDE)]
    for row, column in shots:
        g[row][column] += 1
    return g


def spots(g, k):
    """The counts on spots of k by k squares, from the upper left corner, row by row."""
    return [sum(g[i + u][j + v] for u in range(k) for v in range(k)) for i in range(0, SIDE, k) for j in range(0, SIDE, k)]


def scatter(counts):
    m = sum(counts) / len(counts)
    return m, math.sqrt(sum((x - m) ** 2 for x in counts) / len(counts))


def tables():
    shots = photons()
    g = grid(shots)
    many = {k: 0.0 for k in (1, 2, 5)}            # the mean square over 2000 other sheets
    for s in range(1000, 3000):
        h = grid(photons(s))
        for k in many:
            many[k] += scatter(spots(h, k))[1] ** 2 / 2000
    out = {"photons.csv": [["photon", "row", "column"]] + [[i + 1, a, b] for i, (a, b) in enumerate(shots)]}
    out["spots.csv"] = [["squares_in_spot", "spot", "photons"]] + [[k * k, i + 1, n] for k in (1, 2, 5) for i, n in enumerate(spots(g, k))]
    rows = [["squares_in_spot", "spots", "mean", "scatter_here", "scatter_of_2000_sheets", "root_of_mean"]]
    for k in (1, 2, 5):
        c = spots(g, k)
        m, s = scatter(c)
        rows.append([k * k, len(c), f"{m:.1f}", f"{s:.2f}", f"{math.sqrt(many[k]):.2f}", f"{math.sqrt(m):.2f}"])
    out["scatter.csv"] = rows
    return out


def text(rows):
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(rows)
    return f.getvalue()


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    bad = 0
    for name, rows in tables().items():
        path = os.path.join(HERE, "extract", name)
        if sys.argv[1] == "--check":
            with open(path, newline="", encoding="utf-8") as f:
                same = f.read() == text(rows)
            print(name, "agrees" if same else "DIFFERS")
            bad |= not same
        else:
            with open(path, "w", newline="", encoding="utf-8") as f:
                f.write(text(rows))
            print("wrote", name, len(rows) - 1, "rows")
    return int(bad)


if __name__ == "__main__":
    sys.exit(main())
