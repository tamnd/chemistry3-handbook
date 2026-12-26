#!/usr/bin/env python3
"""How many steps lead from one form of bullvalene with ten numbered CH groups to all the others: nothing is fetched, all answers come
from this program. It needs about a minute.

usage:
  python3 -I fetch.py --check   count again and compare with extract/
  python3 -I fetch.py --write   write extract/forms-by-steps.csv
"""

import csv
import io
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
# The ten places, with rough coordinates for the hand only: 0 the top, 1 to 3 under it, 4 to 6 joined to these by double bonds, and 7 to 9 the
# ring of three. The arms stand at 0, 120 and 240 degrees, against the clock when you look from the top.
ARMS = ((1.0, 0.0), (-0.5, 0.866), (-0.5, -0.866))
PLACES = [(0, 0, 2.97)] + [(r * x, r * y, z) for r, z in ((1.43, 2.44), (1.79, 1.16), (0.88, 0)) for x, y in ARMS]
BONDS = {frozenset(b) for b in [(0, 1), (0, 2), (0, 3), (1, 4), (2, 5), (3, 6), (4, 7), (5, 8), (6, 9), (7, 8), (8, 9), (9, 7)]}
DOUBLE = {frozenset(b) for b in [(1, 4), (2, 5), (3, 6)]}


def hand(places):
    """The sign of the volume that the three neighbours of the top span: it tells the sense of the arms."""
    o, *three = (PLACES[k] for k in places[:4])
    a, b, c = ([p - q for p, q in zip(t, o)] for t in three)
    return (a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])) > 0


def step(k):
    """The bond of the ring that lies across from the arm k opens. Gives for each place of the new form the old place of its CH group."""
    i, j = (n for n in range(3) if n != k)
    new = [7 + k, 7 + i, 7 + j, 4 + k, 4 + i, 4 + j, 1 + k, 1 + i, 1 + j, 0]
    if hand(new) != hand(range(10)):
        for a in (1, 4, 7):
            new[a], new[a + 1] = new[a + 1], new[a]
    old = lambda bonds: {frozenset(new[q] for q in b) for b in bonds}
    opened, closed = BONDS - old(BONDS), old(BONDS) - BONDS
    assert opened == {frozenset((7 + i, 7 + j))} and closed == {frozenset((1 + i, 1 + j))}   # one bond opens and one closes
    assert old(DOUBLE) - DOUBLE == {frozenset((4 + i, 7 + i)), frozenset((4 + j, 7 + j))}     # and two double bonds move
    return new


def one(order):
    """Of the three orders that a turn about the axis makes from one form, the one whose smallest number stands in the first arm."""
    k = min(range(3), key=lambda m: order[1 + m])
    return order[:1] + b"".join(bytes(order[a + (k + m) % 3] for m in range(3)) for a in (1, 4, 7))


def walk():
    ways = [step(k) for k in range(3)]
    start = one(bytes(range(10)))
    seen, edge, count = {start}, {start}, []
    while edge:
        count.append(len(edge))
        edge = {one(bytes(o[k] for k in way)) for o in edge for way in ways} - seen
        seen |= edge
    assert len(seen) == 1209600 == 10 * 9 * 8 * 7 * 6 * 5 * 4 * 3 * 2 // 3
    return [["steps", "forms"], *([n, c] for n, c in enumerate(count))]


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("--check", "--write"):
        sys.exit(__doc__)
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(walk())
    path = os.path.join(HERE, "extract", "forms-by-steps.csv")
    if sys.argv[1] == "--write":
        with open(path, "w", encoding="utf-8") as f:
            f.write(out.getvalue())
        return
    same = open(path, encoding="utf-8").read() == out.getvalue()
    print("ok" if same else "differs:", "forms-by-steps.csv")
    sys.exit(0 if same else 1)


if __name__ == "__main__":
    main()
