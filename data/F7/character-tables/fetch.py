#!/usr/bin/env python3
"""The tables of characters of Volume F7 as a file, from figs/F7/_f7_groups.py. Nobody typed them here.

usage:
  python fetch.py --check     compute the tables again and compare them with extract/
  python fetch.py --write     write extract/character-tables.csv
"""

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "figs", "F7"))
import _f7_groups as g7  # noqa: E402

PATH = os.path.join(HERE, "extract", "character-tables.csv")


def text():
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(["group", "row", "class", "moves_in_class", "character"])
    for g, rows in g7.ROWS.items():
        for name, numbers in rows.items():
            for (k, c), x in zip(g7.HEAD[g], numbers):
                w.writerow([g, name, c, k, f"{x:.6g}"])
    return out.getvalue()


def check():
    """The squares of a row, each times its class, add to the order; two rows give zero. The rows of g and u and E of real tables."""
    bad = 0
    for g, rows in g7.ROWS.items():
        h, size = len(g7.GROUP[g]), [k for k, _ in g7.HEAD[g]]
        names = list(rows)
        for i, a in enumerate(names):
            for b in names[i:]:
                s = sum(k * x * y for k, x, y in zip(size, rows[a], rows[b])) / h
                if abs(s - (a == b)) > 1e-6:
                    print("fault:", g, a, b, s)
                    bad += 1
        print(f"{g}: {len(names)} rows, {h} moves")
    return bad


if __name__ == "__main__":
    if sys.argv[1:] == ["--write"]:
        with open(PATH, "w", encoding="utf-8") as f:
            f.write(text())
    elif sys.argv[1:] != ["--check"]:
        print(__doc__)
        sys.exit(2)
    with open(PATH, encoding="utf-8") as f:
        same = f.read() == text()
    if not same:
        print("fault: extract/character-tables.csv is not what the program gives")
    sys.exit(1 if check() or not same else 0)
