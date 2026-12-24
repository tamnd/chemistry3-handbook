#!/usr/bin/env python3
"""The fifteen character tables of Volume F7: nothing is fetched, all numbers come from this program.

usage:
  python3 -I fetch.py --check   work the tables out again and compare them with extract/tables.csv
  python3 -I fetch.py --write   write extract/tables.csv

The moves, the names of the classes and the names of the rows are those of figs/F7/_f7_groups.py. The numbers are found
once more here, with the four tools of Chapter 6, and the program stops if they are not the same.
"""

import csv
import importlib.util
import io
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "extract", "tables.csv")
HEAD = ["group", "moves", "row", "class", "class_size", "character"]


def groups():
    path = os.path.join(HERE, "..", "..", "..", "figs", "F7", "_f7_groups.py")
    spec = importlib.util.spec_from_file_location("groups", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def whole(x):
    n = round(x)
    if abs(x - n) > 1e-6:
        raise SystemExit(f"fault: {x} is no whole number")
    return n


def find(g, name):
    """All rows of a group, one number for each class, from its moves as matrices."""
    moves, sets = g.GROUP[name], g.CLASS[name]
    h, size = len(moves), [len(c) for c in sets]
    where = {g.index(moves, m): k for k, c in enumerate(sets) for m in c}
    of = [where[k] for k in range(h)]
    table = [[g.index(moves, g.mul(a, b)) for b in moves] for a in moves]
    if sorted(map(sorted, g.classes(moves))) != sorted(sorted(g.index(moves, m) for m in c) for c in sets):
        raise SystemExit(f"fault: the classes of {name}")

    def dot(a, b):
        return whole(sum(n * x * y for n, x, y in zip(size, a, b)) / h)

    # tool 1: ones and signs that multiply as the moves do
    rows = []
    for signs in itertools.product((1, -1), repeat=len(sets)):
        if all(signs[of[a]] * signs[of[b]] == signs[of[table[a][b]]] for a in range(h) for b in range(h)):
            rows.append(tuple(signs))
    # tool 2: ask x, y and z, and their squares and products
    arrow = tuple(whole(g.trace(c[0])) for c in sets)
    twice = [of[table[g.index(moves, c[0])][g.index(moves, c[0])]] for c in sets]
    pool = [arrow]
    while pool:
        f = pool.pop(0)
        for r in rows:                                    # tool 4: take away what is known
            n = dot(f, r)
            f = tuple(x - n * y for x, y in zip(f, r))
        if dot(f, f) != 1:
            continue
        rows.append(f)
        pool += [tuple(x * y for x, y in zip(f, r)) for r in rows]                       # tool 3: a row times a row
        pool.append(tuple((x * x + f[k]) // 2 for x, k in zip(f, twice)))                # the products of two arrows of a row
        pool.append(arrow)
    if len(rows) != len(sets) or sum(r[0] ** 2 for r in rows) != h:
        raise SystemExit(f"fault: {name} has {len(rows)} rows for {len(sets)} classes")
    for a, b in itertools.combinations(rows, 2):
        if dot(a, b):
            raise SystemExit(f"fault: two rows of {name} do not stand at a right angle")
    return rows


def lines():
    g = groups()
    out = []
    for name, head in g.HEAD.items():
        mine, typed = find(g, name), g.ROWS[name]
        if sorted(mine) != sorted(map(tuple, typed.values())):
            raise SystemExit(f"fault: the rows of {name} are not the same")
        for row, numbers in typed.items():
            for (size, word), x in zip(head, numbers):
                out.append([name, len(g.GROUP[name]), row, word, size, x])
    return out


def text():
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows([HEAD, *lines()])
    return f.getvalue()


def main(args):
    if args == ["--write"]:
        with open(PATH, "w", newline="", encoding="utf-8") as f:
            f.write(text())
        return 0
    if args != ["--check"]:
        print(__doc__)
        return 2
    with open(PATH, newline="", encoding="utf-8") as f:
        same = f.read() == text()
    print(len({x[0] for x in lines()}), "tables, each found from its moves, with right angles and with squares that add up")
    print("the file is the same" if same else "fault: the file is another one")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
