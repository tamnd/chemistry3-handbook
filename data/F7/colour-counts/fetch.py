#!/usr/bin/env python3
"""How many different bodies with colored corners: nothing is fetched, all numbers come from this program.

usage:
  python3 -I fetch.py --check   count again and compare with extract/counts.csv
  python3 -I fetch.py --write   write extract/counts.csv

Each line is counted twice: once with the mean of the drawings that the moves leave as they are, and once by putting
the drawings into heaps. The program stops if the two numbers differ.
"""

import csv
import importlib.util
import io
import itertools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PATH = os.path.join(HERE, "extract", "counts.csv")
HEAD = ["body", "group", "acting", "moves", "colors", "drawings", "left_as_they_are", "different"]


def groups():
    path = os.path.join(HERE, "..", "..", "..", "figs", "F7", "_f7_groups.py")
    spec = importlib.util.spec_from_file_location("groups", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def ring(n, z=0.0, start=0.0):
    return [(math.cos(start + 2 * math.pi * k / n), math.sin(start + 2 * math.pi * k / n), z) for k in range(n)]


BODIES = {
    "octahedron": ("Oh", [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)]),
    "cube corners": ("Oh", list(itertools.product((1, -1), repeat=3))),
    "tetrahedron": ("Td", [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)]),
    "square": ("D4h", ring(4)),
    "hexagon": ("D6h", ring(6)),
    "prism": ("D3h", ring(3, 1.0) + ring(3, -1.0)),
    "bipyramid": ("D3h", [(0, 0, 1), (0, 0, -1)] + ring(3)),
}

COLORS = {
    "octahedron": ["AAAAAB", "AAAABB", "AAABBB", "AAAABC", "AAABBC", "AABBCC", "AABBCD", "ABCDEF"],
    "tetrahedron": ["AABB", "AABC", "ABCD"],
    "square": ["AABB", "AABC", "ABCD"],
    "hexagon": ["AAAABB", "AAABBB", "AAAABC", "AAABBC", "AAABCD"],
    "prism": ["AAAABB", "AAABBB"],
    "bipyramid": ["AAABB", "AAABC", "AABBC"],
}


def permutation(act, move, points):
    out = []
    for p in points:
        q = act(move, p)
        near = [j for j, s in enumerate(points) if sum((a - b) ** 2 for a, b in zip(q, s)) < 1e-9]
        if len(near) != 1:
            raise SystemExit("a move carries a corner to a place that is no corner")
        out.append(near[0])
    return tuple(out)


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def orbit_count(drawings, moves):
    left, heaps = set(drawings), 0
    while left:
        first = left.pop()
        left -= {tuple(first[p[i]] for i in range(len(p))) for p in moves}
        heaps += 1
    return heaps


def lines():
    G = groups()
    for body, (name, points) in BODIES.items():
        classes = [(k, n, [permutation(G.act, m, points) for m in c], round(det(c[0]))) for (k, n), c in zip(G.HEAD[name], G.CLASS[name])]
        tasks = [(c, sorted(set(itertools.permutations(c)))) for c in COLORS.get(body, [])]
        if body in ("octahedron", "cube corners"):
            for n in (2, 3) if body == "octahedron" else (2,):
                tasks.append((f"any of {n}", list(itertools.product("ABC"[:n], repeat=len(points)))))
        for colors, drawings in tasks:
            for acting in ("turns", "all moves"):
                use = [c for c in classes if acting == "all moves" or c[3] == 1]
                count = []
                for k, n, moves, _ in use:
                    each = {sum(all(d[p[i]] == d[i] for i in range(len(p))) for d in drawings) for p in moves}
                    if len(each) != 1 or len(moves) != k:
                        raise SystemExit("two moves of one class leave different numbers")
                    count.append((k, n, each.pop()))
                h = sum(k for k, _, _ in count)
                total = sum(k * x for k, _, x in count)
                heaps = orbit_count(drawings, [p for c in use for p in c[2]])
                if total != h * heaps:
                    raise SystemExit("the mean and the heaps do not agree")
                yield [body, name, acting, h, colors, len(drawings), " ".join(f"{k}{n}:{x}" for k, n, x in count), heaps]


def text():
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(HEAD)
    w.writerows(lines())
    return out.getvalue()


if __name__ == "__main__":
    new = text()
    if "--write" in sys.argv:
        with open(PATH, "w", encoding="utf-8") as f:
            f.write(new)
    with open(PATH, encoding="utf-8") as f:
        if f.read() != new:
            raise SystemExit("extract/counts.csv is not what the program gives")
    print("counts.csv:", new.count("\n") - 1, "lines, each counted in two ways")
