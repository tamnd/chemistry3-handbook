"""Shared by the figures of P6, Chapter 9: the two accounts of steam, sheets of flat ice as arrows and as atoms, and the counts.

The first account (heats) is red, the second one (the molecule) is green, and the gap is brown with oblique lines, because it is
a number of ways. A sheet has rows from the top and columns from the left. right[r][c] is True when the arrow on the line from the
point (r, c) to its right neighbour points to the right, and down[r][c] is the same for the line to the neighbour below. The lines
at the right and at the bottom come in again at the opposite edge.

All numbers are computed here or read from data/P2/iapws-ice-water and data/P6/ice-counts, and an `assert` compares them with the text.
"""

import csv
import itertools
from math import log
from pathlib import Path

from _p6_06 import (
    BACK,
    ENERGY,
    FACTOR,
    FILL,
    FULL,
    GREY,
    MANY,
    MARK,
    MEASURED,
    SMALL,
    STORE,
    WAY,
    R,
    arrow,
    card,
    cos,
    exp,
    graph,
    measured,
    page,
    pi,
    places,
    radians,
    random,
    rect,
    sin,
    spin_arrow,
    sqrt,
    tint,
    words,
)
from _p6_numbers import entropy_of_translation
from chb.figlib import elements, models

DATA = Path(__file__).parents[2] / "data"
HEATS, LIGHT = ENERGY, FACTOR


def hatch(c, x0, y0, x1, y1, color=MANY, step=0.16, width=0.5):
    """Oblique lines over the colour of a rectangle, the sign for "many ways"."""
    h, x = y1 - y0, x0 - (y1 - y0) + step / 2
    while x < x1:
        a, b = max(x, x0), min(x + h, x1)
        if b - a > 0.02:
            c.segment((a, y0 + a - x), (b, y0 + b - x), color=color, width=width)
        x += step


def grid(c, xs, y0, y1):
    """Pale upright lines behind a drawing with its own scale."""
    for x in xs:
        c.segment((x, y0), (x, y1), color="light", width=0.6, layer=BACK)


def table(path):
    """The rows of a csv file; a line with # is a remark."""
    with (DATA / path).open(encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


# ---------------------------------------------------------------------------------------------- the two accounts, J/(K mol)

ICE, MELT, WARM, STEAM, PRESS = 37.95, 6007 / 273.15, 75.29 * log(298.15 / 273.15), 44010 / 298.15, R * log(3.170 / 100)
LINES = tuple(round(v, 2) for v in (ICE, MELT, WARM, STEAM, PRESS))
PARTS = (144.91, 43.77, 0.03)
FROM_HEATS, FROM_LIGHT = round(sum(LINES), 2), 188.71
GAP = round(FROM_LIGHT - FROM_HEATS, 2)
assert LINES == (37.95, 21.99, 6.59, 147.61, -28.70) and FROM_HEATS == 185.44 and GAP == 3.27
assert abs(entropy_of_translation(18.015) - PARTS[0]) < 0.01 and abs(sum(PARTS) - FROM_LIGHT) < 0.011

COLD = [(float(r["T_K"]), float(r["Cp_J_per_mol_K"])) for r in table("P2/iapws-ice-water/extract/ice-heat-capacity.csv")]


def _rise():
    """The entropy of ice against the temperature, by adding the area under C/T; below 10 K the heat grows as the cube of T."""
    out, s = [(0.0, 0.0), (10.0, COLD[1][1] / 3)], COLD[1][1] / 3
    for (a, u), (b, v) in itertools.pairwise(COLD[1:]):
        n = 10
        for i in range(n):
            t = a + (b - a) * (i + 0.5) / n
            s += (u + (v - u) * (t - a) / (b - a)) / t * (b - a) / n
        out.append((b, s))
    return out


RISE = _rise()
assert abs(RISE[-1][1] - ICE) < 0.12, RISE[-1]

# ---------------------------------------------------------------------------------------------- the counts
SHEETS = {int(r["molecules"]): int(r["ways"]) for r in table("P6/ice-counts/extract/sheets.csv")}
LIEB = (4 / 3) ** 1.5
assert [SHEETS[n] for n in (4, 9, 16, 25, 36, 49)] == [18, 148, 2970, 143224, 16448400, 4484823396]


def each(n):
    """The ways for each molecule in the sheet with n molecules."""
    return SHEETS[n] ** (1 / n)


assert [f"{each(n):.3f}" for n in (4, 9, 16, 25, 36, 49)] == ["2.060", "1.742", "1.648", "1.608", "1.587", "1.574"]
assert f"{LIEB:.4f}" == "1.5396"


# ---------------------------------------------------------------------------------------------- sheets of arrows
def out(right, down, r, c):
    """The number of arrows that go out at the point (r, c)."""
    return right[r][c] + (not right[r][c - 1]) + down[r][c] + (not down[r - 1][c])


def good(right, down):
    return all(out(right, down, r, c) == 2 for r in range(len(right)) for c in range(len(right[0])))


def all_sheets(rows, cols):
    """All good sheets of a small size with joined edges, by going through the settings."""
    found = []
    for right in itertools.product(itertools.product((True, False), repeat=cols), repeat=rows):
        for down in itertools.product(itertools.product((True, False), repeat=cols), repeat=rows):
            if good(right, down):
                found.append((right, down))
    return found


def random_sheet(rows, cols, seed):
    """A good sheet with joined edges: walk along unused lines until the walk closes, and set each arrow in the direction of the walk."""
    rnd = random.Random(seed)
    right, down = [[None] * cols for _ in range(rows)], [[None] * cols for _ in range(rows)]

    def free(r, c):
        a, b = (r - 1) % rows, (c - 1) % cols
        return [m for m, ok in (("R", right[r][c] is None), ("L", right[r][b] is None), ("D", down[r][c] is None),
                                ("U", down[a][c] is None)) if ok]
    while True:
        start = [(r, c) for r in range(rows) for c in range(cols) if free(r, c)]
        if not start:
            break
        r, c = rnd.choice(start)
        while free(r, c):
            m = rnd.choice(free(r, c))
            if m == "R":
                right[r][c] = True
                c = (c + 1) % cols
            elif m == "L":
                c = (c - 1) % cols
                right[r][c] = False
            elif m == "D":
                down[r][c] = True
                r = (r + 1) % rows
            else:
                r = (r - 1) % rows
                down[r][c] = False
    assert good(right, down)
    return right, down


def draw_sheet(c, x0, y0, right, down, a, stub=0.62, r=0.07, color=WAY, width=1.1, up=None, marks=(), hue=MANY, pale=True):
    """A sheet with its upper left point at (x0, y0) and the points a apart. stub is the part of a line that shows at an edge. Arrows
    that point up get the colour `up`. marks has lines as ("right" or "down", r, c), and these are drawn thick in the colour hue."""
    rows, cols = len(right), len(right[0])
    g = max(1.6 * r, 0.05)

    def line(kind, i, j):
        fits = right[i][j] if kind == "right" else down[i][j]
        dx, dy = (1, 0) if kind == "right" else (0, -1)
        last = j == cols - 1 if kind == "right" else i == rows - 1
        p = (x0 + a * j, y0 - a * i)
        look = {"color": hue, "width": 2.2 * width} if (kind, i, j) in marks else {
            "color": up if up and kind == "down" and not fits else color, "width": width}
        ends = [(p, 0, a)]
        if last:                                            # the line leaves the sheet here and comes in on the other side
            q = (x0, p[1]) if kind == "right" else (p[0], y0)
            ends = [(p, 0, stub * a), (q, -stub * a, 0)]
            if pale:
                look["color"] = tint(look["color"], 0.42)
        for (x, y), s, t in ends:
            s, t = s + (g if s == 0 else 0), t - (g if t in (0, a) else 0)
            u, v = (s, t) if fits else (t, s)
            c.segment((x + dx * u, y + dy * u), (x + dx * v, y + dy * v), arrow="->", **look)
    for i in range(rows):
        for j in range(cols):
            line("right", i, j)
            line("down", i, j)
    for i in range(rows):
        for j in range(cols):
            c.circle((x0 + a * j, y0 - a * i), r, color="ink", fill="ink", width=0.4, layer=MARK)


# ---------------------------------------------------------------------------------------------- flat ice with its atoms
STEP = {"R": (0, 1), "L": (0, -1), "D": (1, 0), "U": (-1, 0)}
BACKWARDS = {"R": "L", "L": "R", "D": "U", "U": "D"}


def near_atoms(right, down):
    """The hydrogen atoms of a sheet: a set of (r, c, direction), each near the point (r, c). A point outside the sheet belongs to a
    neighbour that is not drawn. The edges are cut, so the atom of a cut line is there once for each of its two ends."""
    rows, cols = len(right), len(right[0])
    s = set()
    for i in range(rows):
        for j in range(cols):
            s.add((i, j, "R") if right[i][j] else (i, j + 1, "L"))
            s.add((i, j, "D") if down[i][j] else (i + 1, j, "U"))
        s.add((i, -1, "R") if right[i][cols - 1] else (i, 0, "L"))
    for j in range(cols):
        s.add((-1, j, "D") if down[rows - 1][j] else (0, j, "U"))
    return s


def water_sheet(c, x0, y0, atoms, rows, cols, a, big=0.23, small=0.13, reach=0.8, hue=None, warn=()):
    """Flat ice: oxygen atoms red, hydrogen atoms white, at about a third of the line. A stick is a bond, a dashed line a hydrogen bond."""
    f = 0.35

    def at(i, j):
        return x0 + a * j, y0 - a * i
    for i in range(rows):
        for j in range(cols):
            x, y = at(i, j)
            for m, (di, dj) in STEP.items():
                inside = 0 <= i + di < rows and 0 <= j + dj < cols
                if inside and m in "LU":
                    continue
                e = a if inside else reach * a
                c.segment((x, y), (x + e * dj, y - e * di), color=GREY, width=0.8, dash="dashed", layer=BACK)
    for i, j, m in atoms:
        di, dj = STEP[m]
        x, y = at(i, j)
        inside = 0 <= i < rows and 0 <= j < cols
        h = (x + f * a * dj, y - f * a * di)
        if inside:
            c.segment((x, y), h, width=1.8)
        elements.atom(c, h, "H", r=small, show="none", layer=MARK)
    for i in range(rows):
        for j in range(cols):
            if hue and (i, j) in warn:
                c.circle(at(i, j), big + 0.12, color=hue, width=1.6)
            elements.atom(c, at(i, j), "O", r=big, show="none", layer=MARK)


# ---------------------------------------------------------------------------------------------- a piece of the net of ice
# 27 oxygen atoms of ice Ih round the first one, in angstroms, the long axis last; as in interactive/p6-09-oxygen-net-of-ice
NET = ((0.0, 0.0, 0.0), (-2.253, -1.301, -0.908), (0.0, 2.602, -0.908), (2.253, -1.301, -0.908), (0.0, 0.0, 2.765),
       (-2.253, -1.301, -3.673), (-2.253, -1.301, 3.673), (0.0, 2.602, -3.673), (0.0, 2.602, 3.673), (2.253, -1.301, -3.673),
       (2.253, -1.301, 3.673), (-4.506, 0.0, 0.0), (-2.253, -3.902, 0.0), (-2.253, 3.902, 0.0), (2.253, -3.902, 0.0),
       (2.253, 3.902, 0.0), (4.506, 0.0, 0.0), (0.0, 0.0, -4.581), (-4.506, 2.602, -0.908), (0.0, -5.203, -0.908),
       (4.506, 2.602, -0.908), (-4.506, 0.0, 2.765), (-2.253, -3.902, 2.765), (-2.253, 3.902, 2.765), (2.253, -3.902, 2.765),
       (2.253, 3.902, 2.765), (4.506, 0.0, 2.765))


def around():
    """The lines of the net as pairs, and for each atom the list of its neighbours."""
    lines = [(i, j) for i, j in itertools.combinations(range(len(NET)), 2) if sum((a - b) ** 2 for a, b in zip(NET[i], NET[j])) < 2.9 ** 2]
    assert len(lines) == 37
    return lines, [[j if i == k else i for i, j in lines if k in (i, j)] for k in range(len(NET))]


def seen(p, turn, tilt, at, scale):
    """The place of p on the paper and its nearness. The last number of p is upright, as in the moving figures."""
    (x, y), z = models._place((p[0], p[2], -p[1]), turn, tilt, at, scale)[:2]
    return x, y, z


__all__ = [
    "BACK",
    "BACKWARDS",
    "COLD",
    "ENERGY",
    "FACTOR",
    "FILL",
    "FROM_HEATS",
    "FROM_LIGHT",
    "FULL",
    "GAP",
    "GREY",
    "HEATS",
    "ICE",
    "LIEB",
    "LIGHT",
    "LINES",
    "MANY",
    "MARK",
    "MEASURED",
    "NET",
    "PARTS",
    "RISE",
    "SHEETS",
    "SMALL",
    "STEP",
    "STORE",
    "WAY",
    "R",
    "all_sheets",
    "around",
    "arrow",
    "card",
    "cos",
    "draw_sheet",
    "each",
    "elements",
    "exp",
    "good",
    "graph",
    "grid",
    "hatch",
    "log",
    "measured",
    "near_atoms",
    "out",
    "page",
    "pi",
    "places",
    "radians",
    "random",
    "random_sheet",
    "rect",
    "seen",
    "sin",
    "spin_arrow",
    "sqrt",
    "table",
    "tint",
    "water_sheet",
    "words",
]
