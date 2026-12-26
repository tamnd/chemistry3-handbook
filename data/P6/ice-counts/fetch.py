"""Counts the ways of small pieces of ice, one by one or row by row, and writes the files in extract/. Nothing is fetched.

    python fetch.py --write     writes the files
    python fetch.py --check     counts again and compares with the files

It needs only Python 3.10 or later and no other package. The whole count takes some seconds.
"""

import csv
import io
import itertools
import math
import sys
from pathlib import Path

HERE = Path(__file__).parent
EXTRACT = HERE / "extract"


# ---------------------------------------------------------------------------------------------- flat sheets, row by row
def between(below, above):
    """The ways of the level arrows of one row, for the upright arrows that enter from below and leave above (1 = up)."""
    ways = 0
    for start in (0, 1):                              # the arrow that comes in at the left edge, 1 = to the right
        left = start
        for a, b in zip(below, above):
            left = a + left - b                       # two in and two out at this point
            if left not in (0, 1):
                break
        else:
            ways += left == start                     # the right edge is joined to the left edge
    return ways


def sheet(n):
    """The ways of n rows of n molecules with joined edges."""
    rows = list(itertools.product((0, 1), repeat=n))
    table = [[between(a, b) for b in rows] for a in rows]
    power = table
    for _ in range(n - 1):
        power = [[sum(x * power[k][j] for k, x in enumerate(row) if x) for j in range(len(rows))] for row in table]
    return sum(power[i][i] for i in range(len(rows)))


# ---------------------------------------------------------------------------------------------- any small net, way by way
def ways(points, lines, near):
    """All settings of the lines, as strings of 0 and 1, in which each point has a number of hydrogens near that `near` allows.
    A line is a pair of points. 0 puts its hydrogen near to the first one, 1 near to the second one."""
    good = []
    for setting in itertools.product((0, 1), repeat=len(lines)):
        count = [0] * points
        for line, end in zip(lines, setting):
            count[line[end]] += 1
        if all(c in near for c in count):
            good.append("".join(map(str, setting)))
    return good


# The sheet of two by two. The points are 1 2 above and 3 4 below. The lines: 1 to 2 inside and over the edge, 3 to 4 inside and
# over the edge, 1 to 3 inside and over the edge, 2 to 4 inside and over the edge.
TWO = [(0, 1), (1, 0), (2, 3), (3, 2), (0, 2), (2, 0), (1, 3), (3, 1)]


def cell(places, size, bond):
    """The lines of a piece of a crystal with joined faces: all pairs at the distance of a bond."""
    lines = []
    for (i, p), (j, q) in itertools.combinations(enumerate(places), 2):
        for shift in itertools.product((-1, 0, 1), repeat=3):
            if abs(math.dist(p, [b + s * e for b, s, e in zip(q, shift, size)]) - bond) < 1e-6:
                lines.append((i, j))
    return lines


def cubic():
    """Eight molecules of cubic ice, in a cube with the edge 4."""
    corners = [(0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)]
    return corners + [(x + 1, y + 1, z + 1) for x, y, z in corners], (4, 4, 4), math.sqrt(3)


def hexagonal():
    """Eight molecules of the ice of a freezer, in a brick. The bond has the length 1 and all angles are those of a tetrahedron."""
    a, b = math.sqrt(8 / 3), 1 / 3
    c = 2 * (1 + b)
    low = [(0, 0, 0), (a / 2, a * math.sqrt(3) / 2, 0)]
    side = (a / 2, a / (2 * math.sqrt(3)))
    places = []
    for x, y, _ in low:
        places += [(x, y, 0), (x, y, 1), (x + side[0], y + side[1], 1 + b), (x + side[0], y + side[1], -b)]
    return places, (a, a * math.sqrt(3), c), 1.0


NETS = {
    "square sheet 2 x 2": (4, TWO, (2,)),
    "square sheet 3 x 3": (9, [(3 * r + c, 3 * r + (c + 1) % 3) for r in range(3) for c in range(3)]
                           + [(3 * r + c, 3 * ((r + 1) % 3) + c) for r in range(3) for c in range(3)], (2,)),
    "cubic ice, 8 molecules": (8, cell(*cubic()), (2,)),
    "hexagonal ice, 8 molecules": (8, cell(*hexagonal()), (2,)),
    "honeycomb, 8 points, one or two near": (8, [(4 * r + c, 4 * r + (c + 1) % 4) for r in range(2) for c in range(4)]
                                             + [(0, 5), (2, 7), (4, 1), (6, 3)], (1, 2)),
    "triangles, 4 points, three near": (4, [(0, 1), (1, 0), (2, 3), (3, 2), (0, 2), (2, 0), (1, 3), (3, 1), (0, 3), (3, 0), (1, 2), (2, 1)],
                                        (3,)),
}


def files():
    """The text of each file."""
    def text(rows):
        out = io.StringIO()
        csv.writer(out, lineterminator="\n").writerows(rows)
        return out.getvalue()

    sheets = [("side", "molecules", "ways", "ways_per_molecule")]
    for n in range(2, 8):
        w = sheet(n)
        sheets.append((n, n * n, w, f"{math.exp(math.log(w) / (n * n)):.5f}"))
    nets, listed = [("net", "molecules", "lines", "ways", "ways_per_molecule", "short_count")], []
    for name, (points, lines, near) in NETS.items():
        each = [0] * points
        for a, b in lines:
            each[a] += 1
            each[b] += 1
        assert len(set(each)) == 1, name
        z = each[0]
        good = ways(points, lines, near)
        short = 2 ** (z / 2) * sum(math.comb(z, k) for k in near) / 2**z
        nets.append((name, points, len(lines), len(good), f"{len(good) ** (1 / points):.5f}", f"{short:.5f}"))
        if lines is TWO:
            listed = [("way", "line_12", "line_21", "line_34", "line_43", "line_13", "line_31", "line_24", "line_42")]
            listed += [(i + 1, *w) for i, w in enumerate(good)]
    return {"sheets.csv": text(sheets), "small-nets.csv": text(nets), "two-by-two.csv": text(listed)}


if __name__ == "__main__":
    made = files()
    if "--write" in sys.argv:
        EXTRACT.mkdir(exist_ok=True)
        for name, body in made.items():
            (EXTRACT / name).write_text(body, encoding="utf-8")
    bad = [name for name, body in made.items() if (EXTRACT / name).read_text(encoding="utf-8") != body]
    print("the files hold what this program counts" if not bad else f"other numbers in {bad}")
    sys.exit(bool(bad))
