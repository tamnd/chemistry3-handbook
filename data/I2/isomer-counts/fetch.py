#!/usr/bin/env python3
"""How many forms can a complex have? The count for three shapes with six places and two with four, made in two ways that do not use each other.

usage:
  python3 -I fetch.py            count in both ways, compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

First way: write down every arrangement, turn it in all ways, and put equal ones on one heap. The heaps are the forms.
Second way: for each turn count the arrangements that it leaves unchanged, and take the mean over all turns.
The program needs no network and no other package.
"""

import csv
import io
import itertools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
H = math.sqrt(3) / 2
# places of the six ligands round the metal. The octahedron has the numbers 1 to 6 on +z, +x, +y, -x, -y, -z.
SHAPES = {
    "octahedron": [(0, 0, 1), (1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0), (0, 0, -1)],
    "prism": [(1, 0, H), (-0.5, H, H), (-0.5, -H, H), (1, 0, -H), (-0.5, H, -H), (-0.5, -H, -H)],      # the upright edges have the length of the others
    "hexagon": [(math.cos(k * math.pi / 3), math.sin(k * math.pi / 3), 0) for k in range(6)],
    "square": [(1, 0, 0), (0, 1, 0), (-1, 0, 0), (0, -1, 0)],
    "tetrahedron": [(1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)],
}
FLAT = ("hexagon", "square")
# the ligands of the complex: single ones by letter, and how many ligands AA hold two places that are neighbours
KINDS = [("MA5B", "AAAAAB", 0), ("MA4B2", "AAAABB", 0), ("MA4BC", "AAAABC", 0), ("MA3B3", "AAABBB", 0), ("MA3B2C", "AAABBC", 0),
         ("MA2B2C2", "AABBCC", 0), ("MABCDEF", "ABCDEF", 0), ("M(AA)A2B2", "AABB", 1), ("M(AA)2B2", "BB", 2), ("M(AA)3", "", 3),
         ("MA2B2", "AABB", 0), ("MA2BC", "AABC", 0), ("MABCD", "ABCD", 0)]


def near(p, q):
    return math.dist(p, q) < 1e-9


def moves(places):
    """All ways to put the shape on itself, as lists of places, each with True for a turn and False for a turn with a mirror."""
    gram = [[sum(a * b for a, b in zip(p, q)) for q in places] for p in places]
    out = []
    flat = all(abs(p[2]) < 1e-9 for p in places)
    for perm in itertools.permutations(range(len(places))):
        if all(abs(gram[perm[i]][perm[j]] - gram[i][j]) < 1e-9 for i in range(len(places)) for j in range(i, len(places))):
            if flat:
                out.append((perm, True))               # in a flat shape each mirror can be done by a turn, too
            else:
                three = next(c for c in itertools.combinations(range(len(places)), 3) if abs(det([places[k] for k in c])) > 1e-6)
                out.append((perm, det([places[k] for k in three]) * det([places[perm[k]] for k in three]) > 0))
    return out


def det(m):
    (a, b, c), (d, e, f), (g, h, i) = m
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def edges(places):
    """Pairs of neighbours: the places with the shortest distance."""
    d = {(i, j): math.dist(places[i], places[j]) for i, j in itertools.combinations(range(len(places)), 2)}
    low = min(d.values())
    return [p for p in d if d[p] < low + 1e-9]


def arrangements(letters, twos, pairs, size):
    """Every arrangement: a set of joined pairs and the letters on the places that are left."""
    out = set()
    for joined in itertools.combinations(pairs, twos):
        used = [k for p in joined for k in p]
        if len(set(used)) < len(used):
            continue
        left = [k for k in range(size) if k not in used]
        for word in set(itertools.permutations(letters)):
            out.add((frozenset(joined), tuple(sorted(zip(left, word)))))
    return out


def move(perm, a):
    joined, word = a
    return (frozenset(tuple(sorted((perm[i], perm[j]))) for i, j in joined), tuple(sorted((perm[k], w) for k, w in word)))


def heaps(items, perms):
    left, out = set(items), []
    while left:
        first = min(left, key=lambda a: (sorted(a[0]), a[1]))
        heap = {move(p, first) for p in perms}
        out.append(heap)
        left -= heap
    return out


def word(a):
    """One form in words: a letter for each place in its order, and small letters x, y, z for the places that one ligand joins."""
    joined, single = a
    s = ["?"] * (2 * len(joined) + len(single))
    for name, (i, j) in zip("xyz", sorted(joined)):
        s[i] = s[j] = name
    for k, w in single:
        s[k] = w
    return "".join(s)


def table():
    counts, forms = [], []
    for name, letters, twos in KINDS:
        for shape, places in SHAPES.items():
            if len(places) != len(letters) + 2 * twos:
                continue
            both = moves(places)
            turns = [p for p, t in both if t]
            every = [p for p, _ in both]
            items = arrangements(letters, twos, edges(places), len(places))
            found = heaps(items, turns)
            fixed = [sum(move(p, a) == a for a in items) for p in turns]
            assert sum(fixed) % len(turns) == 0 and sum(fixed) // len(turns) == len(found), (name, shape)
            one = heaps(items, every)
            pairs = 2 * (len(found) - len(one))
            assert pairs == sum(all(move(p, next(iter(h))) not in h for p, t in both if not t) for h in found) if shape not in FLAT else pairs == 0
            counts.append([name, shape, len(items), len(turns), sum(fixed), len(found), len(one)])
            for n, h in enumerate(sorted(found, key=lambda h: (-len(h), min(word(a) for a in h))), 1):
                a = min(h, key=word)
                other = shape not in FLAT and not any(move(p, a) in h for p, t in both if not t)
                forms.append([name, shape, n, word(a), len(h), "yes" if other else "no"])
    return counts, forms


def text(head, rows):
    f = io.StringIO()
    w = csv.writer(f, lineterminator="\n")
    w.writerow(head)
    w.writerows(rows)
    return f.getvalue()


def main():
    counts, forms = table()
    # the numbers of moves: 24 turns of 48 moves for the octahedron, 6 of 12 for the prism, 12 for the flat hexagon, 8 for the square, 12 of 24 for the tetrahedron
    size = {s: (sum(t for _, t in moves(p)), len(moves(p))) for s, p in SHAPES.items()}
    assert size == {"octahedron": (24, 48), "prism": (6, 12), "hexagon": (12, 12), "square": (8, 8), "tetrahedron": (12, 24)}, size
    files = {"counts.csv": text(["complex", "shape", "arrangements", "turns", "unchanged_in_all_turns", "forms", "forms_when_mirror_images_are_one"], counts),
             "forms.csv": text(["complex", "shape", "number", "places", "arrangements", "has_a_mirror_twin"], forms)}
    bad = 0
    for name, body in files.items():
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(body)
        with open(path, encoding="utf-8") as f:
            if f.read() != body:
                bad += 1
                print("fault: another content in", name)
    print(len(counts), "counts and", len(forms), "forms,", bad, "faults")
    return bad


if __name__ == "__main__":
    sys.exit(main() > 0)
