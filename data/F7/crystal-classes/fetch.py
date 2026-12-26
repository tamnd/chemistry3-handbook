#!/usr/bin/env python3
"""The 32 crystal classes, counted: nothing is fetched, all numbers come from this program.

usage:
  python3 -I fetch.py --check   work the table out again and compare it with extract/classes.csv
  python3 -I fetch.py --write   write extract/classes.csv
"""

import collections
import csv
import functools
import io
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "extract", "classes.csv")
HEAD = ["class", "crystal_name", "moves", "centre", "only_turns", "direction", "push_numbers", "voltage"]
ONE = (1, 0, 0, 0, 1, 0, 0, 0, 1)
MINUS = tuple(-x for x in ONE)

# A few moves as matrices of whole numbers. The first group uses the edges of a cube, the second one a cell with two edges at 120 degrees.
QUARTER, SKEW, ACROSS = (0, -1, 0, 1, 0, 0, 0, 0, 1), (0, 0, 1, 1, 0, 0, 0, 1, 0), (1, 0, 0, 0, -1, 0, 0, 0, -1)
SIXTH, FLIP = (1, -1, 0, 1, 0, 0, 0, 0, 1), (0, 1, 0, 1, 0, 0, 0, 0, -1)


@functools.lru_cache(maxsize=None)
def mul(a, b):
    return tuple(sum(a[3 * i + k] * b[3 * k + j] for k in range(3)) for i in range(3) for j in range(3))


def power(a, n):
    return ONE if n == 0 else mul(a, power(a, n - 1))


def trace(a):
    return a[0] + a[4] + a[8]


def det(a):
    return (a[0] * (a[4] * a[8] - a[5] * a[7]) - a[1] * (a[3] * a[8] - a[5] * a[6]) + a[2] * (a[3] * a[7] - a[4] * a[6]))


def close(moves):
    """The smallest group with these moves: multiply by them until nothing new comes."""
    group, new = {ONE}, {ONE}
    while new:
        new = {mul(a, b) for a in new for b in moves} - group
        group |= new
    return frozenset(group)


def sort(group):
    """Two groups are of one kind if they have the same numbers of moves of each kind. Within the 32 classes this is enough."""
    return tuple(sorted(collections.Counter((det(m), trace(m)) for m in group).items()))


def inside(big):
    """All groups inside a group."""
    found = {close([m]) for m in big}
    new = set(found)
    while new:
        pairs = {frozenset([*g, m]) for g in new for m in big if m not in g}
        new = {close(tuple(p)) for p in pairs} - found
        found |= new
    return found


def times(a, sign):
    return tuple(sign * x for x in a)


def names():
    """The names, each with the moves that make the group."""
    c2, c3, up = power(QUARTER, 2), power(SIXTH, 2), times(FLIP, -1)
    s4, across_hex, half = times(power(QUARTER, 3), -1), times(power(SIXTH, 3), -1), power(SIXTH, 3)
    other = mul(QUARTER, ACROSS)
    return [("C1", "1", []), ("Ci", "-1", [MINUS]), ("C2", "2", [c2]), ("Cs", "m", [times(c2, -1)]), ("C2h", "2/m", [c2, MINUS]),
            ("D2", "222", [c2, ACROSS]), ("C2v", "mm2", [c2, times(ACROSS, -1)]), ("D2h", "mmm", [c2, ACROSS, MINUS]),
            ("C4", "4", [QUARTER]), ("S4", "-4", [s4]), ("C4h", "4/m", [QUARTER, MINUS]), ("D4", "422", [QUARTER, ACROSS]),
            ("C4v", "4mm", [QUARTER, times(ACROSS, -1)]), ("D2d", "-42m", [s4, ACROSS]), ("D4h", "4/mmm", [QUARTER, ACROSS, MINUS]),
            ("C3", "3", [c3]), ("S6", "-3", [c3, MINUS]), ("D3", "32", [c3, FLIP]), ("C3v", "3m", [c3, up]), ("D3d", "-3m", [c3, FLIP, MINUS]),
            ("C6", "6", [SIXTH]), ("C3h", "-6", [c3, across_hex]), ("C6h", "6/m", [SIXTH, MINUS]), ("D6", "622", [SIXTH, FLIP]),
            ("C6v", "6mm", [SIXTH, up]), ("D3h", "-6m2", [c3, across_hex, FLIP]), ("D6h", "6/mmm", [SIXTH, half, FLIP, MINUS]),
            ("T", "23", [c2, SKEW]), ("Th", "m-3", [c2, SKEW, MINUS]), ("O", "432", [QUARTER, SKEW]), ("Td", "-43m", [s4, SKEW]),
            ("Oh", "m-3m", [QUARTER, SKEW, other, MINUS])]


def rows():
    cube, prism = close([QUARTER, SKEW, MINUS]), close([SIXTH, FLIP, MINUS])
    kinds = {sort(g) for g in itertools.chain(inside(cube), inside(prism))}
    called = {sort(close(moves)): (name, crystal, close(moves)) for name, crystal, moves in names()}
    if len(kinds) != 32 or set(called) != kinds:
        raise SystemExit(f"fault: {len(kinds)} kinds of groups, {len(called)} names")
    out = []
    for name, crystal, group in called.values():
        n = len(group)
        arrow = sum(map(trace, group))
        # a push has six numbers, and a move changes them like the products of two coordinates
        push = sum(trace(m) * (trace(m) ** 2 + trace(mul(m, m))) // 2 for m in group)
        if arrow % n or push % n:
            raise SystemExit(f"fault: {name} gives no whole number")
        yes = lambda t: "yes" if t else "no"  # noqa: E731
        out.append([name, crystal, n, yes(MINUS in group), yes(all(det(m) == 1 for m in group)), yes(arrow), push // n, yes(push)])
    return out


def text():
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerows([HEAD, *rows()])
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
    table = rows()
    for k, word in ((3, "with a centre"), (4, "with only turns"), (5, "with a direction at rest"), (7, "with a voltage from a push")):
        print(sum(r[k] == "yes" for r in table), "classes", word)
    print("the table is the same" if same else "fault: the table is another one")
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
