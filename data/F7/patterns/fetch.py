#!/usr/bin/env python3
"""The 17 plane groups, worked out from a few moves each: nothing is fetched, all answers come from this program.

usage:
  python3 -I fetch.py --check   work both tables out again and compare them with extract/
  python3 -I fetch.py --write   write extract/moves.csv and extract/groups.csv
"""

import csv
import io
import itertools
import os
import sys
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
HALF = F(1, 2)
# A move is (a, b, c, d, u, v): the point x, y of the cell goes to a x + b y + u, c x + d y + v.
ONE = (1, 0, 0, 1, F(0), F(0))
HALFTURN, QUARTER = (-1, 0, 0, -1, F(0), F(0)), (0, -1, 1, 0, F(0), F(0))
THIRD, SIXTH = (0, -1, 1, -1, F(0), F(0)), (1, -1, 1, 0, F(0), F(0))
MIDDLE = (1, 0, 0, 1, HALF, HALF)                                          # the second point of a centred cell


def flip(u=0, v=0):
    """The mirror that sends x to -x, with a step."""
    return (-1, 0, 0, 1, F(u), F(v))


SWAP, SWAP_BACK = (0, 1, 1, 0, F(0), F(0)), (0, -1, -1, 0, F(0), F(0))
# name, old short name, lattice, the moves that make the group
NAMES = [
    ("p1", "p1", "oblique", []), ("p2", "p2", "oblique", [HALFTURN]),
    ("pm", "pm", "rectangular", [flip()]), ("pg", "pg", "rectangular", [flip(0, HALF)]), ("cm", "cm", "centred", [flip(), MIDDLE]),
    ("p2mm", "pmm", "rectangular", [HALFTURN, flip()]), ("p2mg", "pmg", "rectangular", [HALFTURN, flip(HALF, 0)]),
    ("p2gg", "pgg", "rectangular", [HALFTURN, flip(HALF, HALF)]), ("c2mm", "cmm", "centred", [HALFTURN, flip(), MIDDLE]),
    ("p4", "p4", "square", [QUARTER]), ("p4mm", "p4m", "square", [QUARTER, flip()]), ("p4gm", "p4g", "square", [QUARTER, flip(HALF, HALF)]),
    ("p3", "p3", "hexagonal", [THIRD]), ("p3m1", "p3m1", "hexagonal", [THIRD, SWAP_BACK]), ("p31m", "p31m", "hexagonal", [THIRD, SWAP]),
    ("p6", "p6", "hexagonal", [SIXTH]), ("p6mm", "p6m", "hexagonal", [SIXTH, SWAP]),
]
SHAPE = {"oblique": None, "rectangular": (1, 0, 2), "centred": (1, 0, 2), "square": (1, 0, 1), "hexagonal": (2, -1, 2)}


def mul(p, q):
    """First q and then p, with the step brought back into the cell."""
    a, b, c, d, u, v = p
    e, f, g, h, s, t = q
    return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h, (a * s + b * t + u) % 1, (c * s + d * t + v) % 1)


def close(moves):
    group, new = {ONE}, {ONE}
    while new:
        new = {mul(p, q) for p in new for q in moves} - group
        group |= new
    return sorted(group, key=lambda m: (m[0] * m[3] - m[1] * m[2] != 1, -m[0] - m[3], [float(x) for x in m]))


def order(m):
    """The order of a turn from the sum of its diagonal."""
    return {2: 1, 1: 6, 0: 4, -1: 3, -2: 2}[m[0] + m[3]]


def copies(m):
    """The same move with a few more steps of the lattice."""
    return [(*m[:4], m[4] + i, m[5] + j) for i, j in itertools.product(range(-2, 3), repeat=2)]


def centre(m):
    """The point that a turn leaves where it is."""
    a, b, c, d, u, v = m
    det = (1 - a) * (1 - d) - b * c
    return (F((1 - d) * u + b * v) / det, F(c * u + (1 - a) * v) / det)


def along(m):
    """The part of the step of a mirror that goes along its line: half of the step that you get when you do the move twice."""
    a, b, c, d, u, v = m
    return ((a * u + b * v + u) / 2, (c * u + d * v + v) / 2)


def answers(lattice, group):
    steps = {m[4:] for m in group if m[:4] == ONE[:4]}
    full = lambda s: (s[0] % 1, s[1] % 1) in steps  # noqa: E731
    turns = [m for m in group if m[0] * m[3] - m[1] * m[2] == 1 and m[:4] != ONE[:4]]
    flips = [k for m in group if m[0] * m[3] - m[1] * m[2] == -1 for k in copies(m)]
    mirrors = [k for k in flips if along(k) == (0, 0)]
    glides = [k for k in flips if not full(along(k))]                      # the lines on which only a slide with the mirror fits
    most = max([order(m) for m in turns], default=1)
    centres = {(x % 1, y % 1) for m in turns if order(m) == most for k in copies(m) for x, y in [centre(k)]}
    on = lambda p: any(((k[0] * p[0] + k[1] * p[1] + k[4], k[2] * p[0] + k[3] * p[1] + k[5]) == p) for k in mirrors)  # noqa: E731
    ways = len({k[:4] for k in mirrors})
    return {"largest_turn": most, "moves": len(group) // len(steps), "mirror": bool(mirrors), "mirror_ways": ways,
            "centres_on_mirrors": bool(mirrors) and bool(centres) and all(map(on, centres)), "glide": bool(glides)}


def key(r):
    """The key of the chapter: at most four questions for one pattern."""
    turn = r["largest_turn"]
    if not r["mirror"]:
        return {1: ("p1", "pg"), 2: ("p2", "p2gg")}[turn][r["glide"]] if turn < 3 else f"p{turn}"
    if turn == 1:
        return "cm" if r["glide"] else "pm"
    if turn == 2 and r["mirror_ways"] == 1:
        return "p2mg"
    pair = {2: ("c2mm", "p2mm"), 3: ("p31m", "p3m1"), 4: ("p4gm", "p4mm"), 6: ("p6mm", "p6mm")}[turn]
    return pair[r["centres_on_mirrors"]]


def keeps(m, lattice):
    """All distances stay: the matrix does not change the table of lengths of the cell."""
    if SHAPE[lattice] is None:
        return m[:4] in (ONE[:4], HALFTURN[:4])
    p, q, r = SHAPE[lattice]
    a, b, c, d = m[:4]
    return (p * a * a + 2 * q * a * c + r * c * c, p * a * b + q * (a * d + b * c) + r * c * d, p * b * b + 2 * q * b * d + r * d * d) == (p, q, r)


def tables():
    moves, groups = [["name", "a", "b", "c", "d", "u", "v"]], []
    for name, old, lattice, first in NAMES:
        group = close(first)
        if not all(keeps(m, lattice) for m in group):
            raise SystemExit(f"fault: a move of {name} changes a distance")
        row = answers(lattice, group)
        if key(row) != name:
            raise SystemExit(f"fault: the key leads from {name} to {key(row)}")
        moves += [[name, *m] for m in group]
        groups.append([name, old, lattice, *[("no", "yes")[v] if isinstance(v, bool) else v for v in row.values()]])
    if len({tuple(g[2:]) for g in groups}) != 17:
        raise SystemExit("fault: two names have the same answers")
    return {"moves.csv": moves, "groups.csv": [["name", "old_name", "lattice", *row], *groups]}


def text(rows):
    f = io.StringIO()
    csv.writer(f, lineterminator="\n").writerows(rows)
    return f.getvalue()


def main(args):
    if args not in (["--write"], ["--check"]):
        print(__doc__)
        return 2
    good = True
    for name, rows in tables().items():
        path = os.path.join(HERE, "extract", name)
        if args == ["--write"]:
            with open(path, "w", newline="", encoding="utf-8") as f:
                f.write(text(rows))
        else:
            with open(path, newline="", encoding="utf-8") as f:
                same = f.read() == text(rows)
            good &= same
            print(name, "is the same" if same else "is another one")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
