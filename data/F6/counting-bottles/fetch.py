#!/usr/bin/env python3
"""Counts of forms and bottles, 1865 to 1876, for the chapter on the shape of molecules.

usage:
  python fetch.py --check     count all forms again and compare them with the tables, without the network

The tables were typed from pictures of the pages. CITATION.md has the addresses of the scans.
"""

import csv
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
faults = []


def fault(text):
    faults.append(text)
    print("fault: " + text)


def rows(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def turns(*first):
    """All turns that one gets from the first ones."""
    n = len(first[0])
    known, new = {tuple(range(n))}, [tuple(range(n))]
    while new:
        a = new.pop()
        for b in first:
            c = tuple(a[i] for i in b)
            if c not in known:
                known.add(c)
                new.append(c)
    return known


def count(marks, group):
    """How many patterns of the marks stay different when the body may turn."""
    return len({min(tuple(p[i] for i in g) for g in group) for p in set(itertools.permutations(marks))})


SQUARE = turns((1, 2, 3, 0), (3, 2, 1, 0))
TETRAHEDRON = turns((1, 2, 0, 3), (1, 0, 3, 2))
RING = turns((1, 2, 3, 4, 5, 0), (5, 4, 3, 2, 1, 0))


def third(first):
    """Six places of a ring, two marks: how many forms come from one more mark?"""
    found = set()
    for i in set(range(6)) - set(first):
        now = ["A" if k in first else "B" if k == i else "H" for k in range(6)]
        found.add(min(tuple(now[j] for j in g) for g in RING))
    return len(found)


def check():
    for r in rows("flat-and-space.csv"):
        ours = count(r["groups"], SQUARE), count(r["groups"], TETRAHEDRON)
        if ours != (int(r["flat"]), int(r["tetrahedron"])):
            fault(f"{r['groups']}: we count {ours}")
        print(f"{r['groups']}  flat {ours[0]}  tetrahedron {ours[1]}")
    for r in rows("active.csv"):
        four = len({r[f"group_{k}"] for k in (1, 2, 3, 4)})
        if (four == 4) != (r["in_the_list"] == "yes") or (four == 4) != (int(r["marked_carbons"]) > 0):
            fault(f"{r['substance']}: {four} different groups")
        print(f"{r['substance']:24} {four} different groups")
    for r in rows("places.csv"):
        a, b = (int(x) - 1 for x in r["place"].split("."))
        if r["acids"] and third((a, b)) != int(r["acids"]):
            fault(f"{r['name_1876']}: we count {third((a, b))}")
        print(f"{r['name_1876']:22} place {r['place']}: {third((a, b))} forms with a third mark")
    v = {r["quantity"]: float(r["value_mm"]) for r in rows("size.csv")}
    for path, size in (("mean free path after Meyer", "diameter as printed"), ("mean free path after Maxwell", "diameter with the value of Maxwell")):
        ours = 8 * v["condensation of air"] * v[path]
        if abs(ours / v[size] - 1) > 0.001:
            fault(f"{size}: we get {ours}")
        print(f"8 x 0.000866 x {v[path]:.6f} mm = {ours:.4e} mm")


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
