#!/usr/bin/env python3
"""The twenty forms of a molecule AX5 with five numbered atoms, and the thirty steps of Berry between them: nothing is fetched, all
answers come from this program.

usage:
  python3 -I fetch.py --check   work both tables out again and compare them with extract/
  python3 -I fetch.py --write   write extract/forms.csv and extract/steps.csv
"""

import csv
import io
import itertools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ATOMS = (1, 2, 3, 4, 5)
R3 = math.sqrt(3) / 2
# The five places: up, down, and three round the axis, against the clock when you look from the top.
PLACES = ((0, 0, 1), (0, 0, -1), (1, 0, 0), (-0.5, R3, 0), (-0.5, -R3, 0))
# The six turns of this shape as orders of the places: the place k gets what stood at the place turn[k].
THIRD, HALF = (0, 1, 4, 2, 3), (1, 0, 2, 4, 3)


def after(p, q):
    return tuple(p[k] for k in q)


def close(moves):
    group, new = {tuple(range(5))}, {tuple(range(5))}
    while new:
        new = {after(p, q) for p in new for q in moves} - group
        group |= new
    return sorted(group)


TURNS = close([THIRD, HALF])


def name(order):
    """The two atoms on the axis, the smaller number first. Seen from the smaller one, the other three rise against the clock (+) or with
    it (-)."""
    up, down, *ring = order
    if up > down:
        up, down, ring = down, up, ring[::-1]
    k = ring.index(min(ring))
    ring = ring[k:] + ring[:k]
    return f"{up}{down}{'+' if ring[1] < ring[2] else '-'}"


def forms():
    """All 120 orders on the five places. Orders that a turn of the whole shape carries into each other are one form."""
    out = {}
    for order in itertools.permutations(ATOMS):
        out.setdefault(frozenset(after(order, t) for t in TURNS), set()).add(name(order))
    assert len(out) == 20 and all(len(k) == 6 and len(v) == 1 for k, v in out.items())
    return sorted(v.pop() for v in out.values())


def spread(order, stays, way):
    """The five directions while the step goes on: way = 0 is the start, 1/2 is the pyramid and 1 is the end. The atom at the place
    `stays` of the ring does not move. The angle between the two atoms of the axis closes from 180 to 120 degrees, and the angle
    between the other two of the ring opens from 120 to 180 degrees."""
    ring = order[2:]
    k = ring.index(stays)
    left, right = ring[(k + 1) % 3], ring[(k + 2) % 3]
    out = {stays: (1.0, 0.0, 0.0)}
    a, b = math.radians(90 + 30 * way), math.radians(120 - 30 * way)
    out[order[0]], out[order[1]] = (math.cos(a), 0, math.sin(a)), (math.cos(a), 0, -math.sin(a))
    out[left], out[right] = (math.cos(b), math.sin(b), 0), (math.cos(b), -math.sin(b), 0)
    return out


def angle(p, q):
    return math.degrees(math.acos(max(-1, min(1, sum(a * b for a, b in zip(p, q))))))


def read_off(where):
    """The name of the form from five directions: the pair with 180 degrees is the axis, and a determinant tells the hand."""
    axis = [pair for pair in itertools.combinations(ATOMS, 2) if abs(angle(where[pair[0]], where[pair[1]]) - 180) < 1e-4]
    assert len(axis) == 1
    a, b = axis[0]
    i, j, k = (where[n] for n in ATOMS if n not in axis[0])
    up = where[a]
    # i to j to k against the clock when seen from a: (i x j) points toward a
    cross = (i[1] * j[2] - i[2] * j[1], i[2] * j[0] - i[0] * j[2], i[0] * j[1] - i[1] * j[0])
    return f"{a}{b}{'+' if sum(p * q for p, q in zip(cross, up)) > 0 else '-'}"


def an_order(form):
    a, b = int(form[0]), int(form[1])
    ring = [n for n in ATOMS if n not in (a, b)]
    return (a, b, *(ring if form[2] == "+" else ring[::-1]))


def steps():
    """From each form three steps, one for each atom of the ring that can stay."""
    out = {}
    for form in forms():
        order = an_order(form)
        assert name(order) == form == read_off(spread(order, order[2], 0))
        half = spread(order, order[2], 0.5)
        four = [half[n] for n in ATOMS if n != order[2]]
        assert all(abs(angle(p, (1, 0, 0)) - 105) < 1e-6 for p in four)                    # four equal bonds round the one that stays
        out[form] = {stays: read_off(spread(order, stays, 1)) for stays in order[2:]}
    assert all(out[b][s] == a for a, row in out.items() for s, b in row.items())           # each step can be undone with the same atom
    return out


def far(start, ways):
    """The smallest number of steps from one form to each other one."""
    seen, edge = {start: 0}, [start]
    while edge:
        edge = [b for a in edge for b in ways[a].values() if b not in seen and not seen.update({b: seen[a] + 1})]
    return seen


def even(form):
    """Whether an even number of exchanges of two atoms brings the order of this form to 1, 2, 3, 4, 5."""
    order = an_order(form)
    return sum(p > q for p, q in itertools.combinations(order, 2)) % 2 == 0


def tables():
    ways = steps()
    d = far("12+", ways)
    other = {"+": "-", "-": "+"}
    for form in ways:
        reach = far(form, ways)
        assert [list(reach.values()).count(n) for n in range(6)] == [1, 3, 6, 6, 3, 1]
        assert reach[form[:2] + other[form[2]]] == 5                                       # the mirror image is the last one
        assert all(even(form) != even(b) for b in ways[form].values())
    lines = [["form", "axis", "ring_from_the_first_against_the_clock", "even", "steps_from_12+"]]
    for form in sorted(ways, key=lambda f: (d[f], f)):
        order = an_order(form)
        lines.append([form, form[:2], "".join(map(str, order[2:])), "yes" if even(form) else "no", d[form]])
    moves = [["from", "stays", "to"]]
    for a in sorted(ways):
        for stays, b in sorted(ways[a].items()):
            if a < b:
                moves.append([a, stays, b])
    assert len(moves) == 31
    return {"forms.csv": lines, "steps.csv": moves}


def text(rows):
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(rows)
    return out.getvalue()


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("--check", "--write"):
        sys.exit(__doc__)
    bad = 0
    for file, rows in tables().items():
        path = os.path.join(HERE, "extract", file)
        if sys.argv[1] == "--write":
            with open(path, "w", encoding="utf-8") as f:
                f.write(text(rows))
        elif open(path, encoding="utf-8").read() != text(rows):
            print("differs:", file)
            bad = 1
        else:
            print("ok", file, len(rows) - 1, "lines")
    sys.exit(bad)


if __name__ == "__main__":
    main()
