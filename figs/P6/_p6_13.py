"""Shared by the figures of P6, Chapter 13: sheets of dark and light squares, the counts of small grids, the game with a die, the ring of
four places, the thread with wound pieces, and the densities of carbon dioxide on both sides of the boiling line.

Dark is +1 and light is -1. A temperature is kT divided by the price of a pair of neighbours. A break, a pair of unequal neighbours, is a
short red line. All numbers are computed here or read from data/P6/small-grids and data/P3/real-gases, and an `assert` compares them with
the text.
"""

import csv
import itertools
from math import cosh, factorial, log, log10, sinh, tanh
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

DATA = Path(__file__).parents[2] / "data"
DARK = "#2B5C9E"                  # the dark side of a square of paper
TOP = 2 / log(1 + sqrt(2))        # Onsager's temperature of the sheet without end
DIE = 4 / log(6)                  # the temperature of an ordinary die


def table(path):
    """The rows of a csv file; a line with # is a remark."""
    with (DATA / path).open(encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


# ---------------------------------------------------------------------------------------------- counts
def energies(grid):
    """How many ways have each energy, for "4 x 4" and the others in ways.csv."""
    out = {}
    for r in table("P6/small-grids/extract/ways.csv"):
        if r["grid"] == grid:
            out[int(r["energy"])] = out.get(int(r["energy"]), 0) + int(r["ways"])
    return dict(sorted(out.items()))


SIXTEEN = energies("4 x 4")
assert sum(SIXTEEN.values()) == 65536 and SIXTEEN[0] == 20524 and SIXTEEN[-24] == 32


def shares(t, ways=None):
    """The share of each energy at the temperature t."""
    w = {e: n * exp(-e / t) for e, n in (ways or SIXTEEN).items()}
    q = sum(w.values())
    return {e: v / q for e, v in w.items()}


assert [round(100 * shares(t)[-32]) for t in (2.0, 2.5, 3.0)] == [66, 34, 15]


def column(name, file="mean-mark-by-size.csv"):
    """The points (temperature, value) of one column of a file of data/P6/small-grids."""
    return [(float(r["kT_over_price"]), float(r[name])) for r in table("P6/small-grids/extract/" + file)]


def endless(t):
    """The mean mark of the flat sheet without end."""
    return (1 - sinh(2 / t) ** -4) ** 0.125 if t < TOP else 0.0


def average(t, z=4):
    """The mean mark of the average neighbour, for z neighbours."""
    m = 1.0
    for _ in range(20000):
        m = tanh(z * m / t)
    return m if m > 1e-2 else 0.0


assert f"{TOP:.3f} {DIE:.3f} {endless(2):.3f} {endless(2.2):.3f} {average(2):.3f}" == "2.269 2.232 0.911 0.785 0.958"


# ---------------------------------------------------------------------------------------------- the game
def around(i, n=4):
    """The four neighbours of the place i, counted from 0, on a sheet of n x n squares with joined edges."""
    r, c = divmod(i, n)
    return ((r - 1) % n * n + c, r * n + (c - 1) % n, r * n + (c + 1) % n, (r + 1) % n * n + c)


def play(t, rounds, seed, start=None):
    """The grid of 16 squares after 0, 1, 2 and more rounds. A round goes once through all squares in their order."""
    rnd = random.Random(seed)
    s = list(start) if start else [1] * 16
    out = [tuple(s)]
    pass_ = {4: exp(-4 / t), 8: exp(-8 / t)}
    for _ in range(rounds):
        for i in range(16):
            cost = 2 * s[i] * sum(s[j] for j in around(i))
            if cost <= 0 or rnd.random() < pass_[cost]:
                s[i] = -s[i]
        out.append(tuple(s))
    return out


def marks(rows):
    """A grid from words such as "D L D D"."""
    return tuple(1 if a == "D" else -1 for a in "".join(rows).replace(" ", ""))


START = marks(("DLLD", "LDLD", "DLDL", "LLDD"))            # the moving figure and its still picture begin with this grid
GAMES = {1.5: 4, 2.232: 12, 3.0: 4, 5.0: 4}                # the temperatures of the moving figure, each with its fixed start


def games(rounds, first=100):
    """The mean mark over all rounds, for ten games that begin with all squares dark."""
    out = []
    for seed in range(first, first + 10):
        lot = play(DIE, rounds, seed)[1:]
        out.append(sum(abs(sum(s)) for s in lot) / (16 * rounds))
    return out


def count_sixteen(t):
    """The mean mark of the grid of 16 squares from the full count."""
    q = m = 0.0
    for r in table("P6/small-grids/extract/ways.csv"):
        if r["grid"] == "4 x 4":
            w = int(r["ways"]) * exp(-(int(r["energy"]) + 32) / t)
            q, m = q + w, m + w * abs(int(r["sum_of_marks"])) / 16
    return m / q


assert f"{count_sixteen(DIE):.3f}" == "0.856"

# ---------------------------------------------------------------------------------------------- the ring of four places, the thread
def ring(y, b):
    """The shares of 0, 1, 2, 3 and 4 full places. y is the pressure, measured from the one that fills half."""
    x = y / b
    w = (1, 4 * x, (4 * b + 2) * x**2, 4 * b**2 * x**3, b**4 * x**4)
    return [v / sum(w) for v in w]


def full(y, b):
    return sum(i * p for i, p in enumerate(ring(y, b))) / 4


assert [round(100 * full(y, b)) for b in (1, 3, 9) for y in (0.5, 2)] == [33, 67, 24, 76, 15, 85]


def wound(n, s, a=1e-3):
    """The share of wound links in a thread of n links with at most one wound piece."""
    q = 1 + a * sum((n - j + 1) * s**j for j in range(1, n + 1))
    return a / q * sum(j * (n - j + 1) * s**j for j in range(1, n + 1)) / n


assert [round(100 * wound(n, s)) for n in (20, 100) for s in (1.0, 1.1, 1.2, 1.4)] == [6, 16, 33, 69, 28, 80, 90, 95]

# ---------------------------------------------------------------------------------------------- carbon dioxide, K and g/cm3
CRITICAL = 304.1282
LINE = [(float(r["T_K"]), 0.0440095 / float(r["V_liquid_L_mol"]), 0.0440095 / float(r["V_vapour_L_mol"]))
        for r in table("P3/real-gases/extract/co2-boiling.csv")]
MIDDLE = 0.0440095 / 0.09411814


def densities(celsius):
    """The densities of liquid and vapour, straight between two rows of the data."""
    t = celsius + 273.15
    for (a, l0, v0), (b, l1, v1) in itertools.pairwise(LINE):
        if a <= t <= b:
            k = (t - a) / (b - a)
            return l0 + k * (l1 - l0), v0 + k * (v1 - v0)
    raise AssertionError(t)


# ---------------------------------------------------------------------------------------------- drawing
def cell(c, x, y, a, dark, edge=GREY, width=0.6, pale=False):
    """A square of paper with its lower left corner at (x, y), dark or light side up."""
    color = tint(DARK, 0.6) if pale else DARK
    rect(c, x, y, x + a, y + a, color=edge, width=width)
    c.path([(x, y), (x + a, y), (x + a, y + a), (x, y + a)], closed=True, color=edge, width=width, fill=color if dark else "white")


def sheet(c, x, y, a, s, n=None, **kw):
    """A small sheet with its lower left corner at (x, y). s has the marks, row by row from the top, n in a row."""
    n = n or int(sqrt(len(s)) + 0.5)
    rows = len(s) // n
    for i, v in enumerate(s):
        r, k = divmod(i, n)
        cell(c, x + a * k, y + a * (rows - 1 - r), a, v > 0, **kw)


def large(t):
    """The rows of the large sheet of data/P6/small-grids at 2.0, 2.27 or 3.5, as words of # and dots."""
    rows = [r["squares"] for r in table("P6/small-grids/extract/three-large-grids.csv") if float(r["kT_over_price"]) == t]
    assert len(rows) == 100
    return rows


def edge_loops(cells):
    """The closed edges of a set of squares (column, row), each as unit steps with the squares on the left hand."""
    out = {}
    for u, v in cells:
        for (du, dv), p, q in (((0, -1), (u, v), (u + 1, v)), ((1, 0), (u + 1, v), (u + 1, v + 1)),
                               ((0, 1), (u + 1, v + 1), (u, v + 1)), ((-1, 0), (u, v + 1), (u, v))):
            if (u + du, v + dv) not in cells:
                out.setdefault(p, []).append(q)
    loops = []
    while out:
        first = min(out)
        loop, p, d = [first], first, None
        while True:
            ways = out[p]
            # where two squares touch at a corner, turn left and stay with the same square
            q = ways[0] if len(ways) == 1 else next(w for w in ways if d is None or (w[0] - p[0], w[1] - p[1]) == (-d[1], d[0]))
            ways.remove(q)
            if not ways:
                del out[p]
            d, p = (q[0] - p[0], q[1] - p[1]), q
            if p == first:
                break
            loop.append(p)
        loops.append(loop)
    return loops


def one_outline(cells):
    """The outline of a connected set of squares as one closed line. A cut through the squares leads to each hole."""
    loops = edge_loops(cells)
    where = {(p, q): n for n, loop in enumerate(loops) for p, q in zip(loop, loop[1:] + loop[:1])}
    outer = min(range(len(loops)), key=lambda n: min(loops[n]))
    cut = {}
    for n in range(len(loops)):
        if n != outer:
            u, v = min(loops[n])                      # the lower left corner of the hole; its left side is the step (u, v) to (u, v + 1)
            side = ((u, v), (u, v + 1)) if ((u, v), (u, v + 1)) in where else ((u, v + 1), (u, v))
            b = u - 1
            while (b - 1, v) in cells:
                b -= 1
            cut.setdefault(((b, v + 1), (b, v)), []).append((n, side))

    def walk(n, start=0):
        loop = loops[n][start:] + loops[n][:start]
        for p, q in zip(loop, loop[1:] + loop[:1]):
            yield p
            for m, (h, k) in cut.get((p, q), ()):
                yield (p[0], h[1] + 0.5) if h[1] < k[1] else (p[0], k[1] + 0.5)
                mid = (h[0], (h[1] + k[1]) / 2)
                yield mid
                ring = list(walk(m, loops[m].index(k)))
                yield from ring
                yield mid
                yield (p[0], mid[1])
    return list(walk(outer))


def big(c, x, y, a, rows, turn=False, color=DARK):
    """A large sheet of side a with its lower left corner at (x, y). Each dark island is one outline; turn changes dark and light."""
    n, k = len(rows), a / len(rows)
    rest = {(u, n - 1 - r) for r, row in enumerate(rows) for u, v in enumerate(row) if (v == "#") != turn}
    while rest:
        todo = [rest.pop()]
        island = set(todo)
        while todo:
            u, v = todo.pop()
            for near in ((u + 1, v), (u - 1, v), (u, v + 1), (u, v - 1)):
                if near in rest:
                    rest.remove(near)
                    island.add(near)
                    todo.append(near)
        pts = one_outline(island)
        # leave out the points in the middle of a straight side
        pts = [p for q, p, s in zip(pts[-1:] + pts[:-1], pts, pts[1:] + pts[:1])
               if (p[0] - q[0]) * (s[1] - p[1]) != (p[1] - q[1]) * (s[0] - p[0]) or (s[0] - p[0]) * (p[0] - q[0]) + (s[1] - p[1]) * (p[1] - q[1]) < 0]
        c.path([(x + k * u, y + k * v) for u, v in pts], closed=True, color=None, fill=color)
    rect(c, x, y, x + a, y + a, color=GREY, width=0.7)
    return n


def break_mark(c, x, y, upright=True, h=0.3, width=2.4):
    """The sign of a break: a short red line between two squares, with its middle at (x, y)."""
    d = (0, h / 2) if upright else (h / 2, 0)
    c.segment((x - d[0], y - d[1]), (x + d[0], y + d[1]), color=ENERGY, width=width, layer=MARK)


def loop(c, x, y, s, a=0.42, gap=0.2, joints="break", **kw):
    """Four squares in a ring, with the middle at (x, y). s goes round from the upper left one. joints="break" draws a red line where
    neighbours differ, "pair" a dark one where both are dark."""
    d = (a + gap) / 2
    at = ((-d, d), (d, d), (d, -d), (-d, -d))
    for (u, v), m in zip(at, s):
        cell(c, x + u - a / 2, y + v - a / 2, a, m > 0, **kw)
    mid = ((0, d, True), (d, 0, False), (0, -d, True), (-d, 0, False))
    for i, (u, v, up) in enumerate(mid):
        p, q = s[i], s[(i + 1) % 4]
        if joints == "break" and p != q:
            break_mark(c, x + u, y + v, up, h=0.8 * a)
        if joints == "pair" and p > 0 and q > 0:
            w = gap / 2 + 0.02
            c.segment((x + u - (w if up else 0), y + v - (0 if up else w)), (x + u + (w if up else 0), y + v + (0 if up else w)),
                      color=MANY, width=3.2, layer=MARK)


def decades(low, high):
    """Ticks for a scale in powers of ten: their places and their names."""
    names = []
    for i in range(low, high + 1):
        names.append(str(10**i) if 0 <= i <= 3 else f"{10**i:,}".replace(",", "{,}") if i > 3 else f"{10.0**i:.{-i}f}")
    return list(range(low, high + 1)), names


def face(c, x, y, n, a=0.62, color="ink"):
    """The face of a die with n points, with its middle at (x, y)."""
    c.rounded_rect(x - a / 2, y - a / 2, x + a / 2, y + a / 2, 0.14 * a, color=color, width=0.9, fill="white")
    d = 0.27 * a
    spots = {1: ((0, 0),), 6: ((-1, -1), (-1, 0), (-1, 1), (1, -1), (1, 0), (1, 1))}[n]
    for u, v in spots:
        c.circle((x + d * u, y + d * v), 0.085 * a, color=color, fill=color, width=0.3, layer=MARK)


__all__ = [
    "BACK", "CRITICAL", "DARK", "DIE", "ENERGY", "FACTOR", "FILL", "FULL", "GAMES", "GREY", "LINE", "MANY", "MARK", "MEASURED", "MIDDLE",
    "SIXTEEN", "SMALL", "START", "STORE", "TOP", "WAY", "around", "arrow", "average", "big", "break_mark", "card", "cell", "column", "cos",
    "cosh", "count_sixteen", "decades", "densities", "endless", "exp", "face", "factorial", "full", "games", "graph", "large", "log", "log10", "loop", "marks",
    "measured", "page", "pi", "places", "play", "radians", "random", "rect", "ring", "shares", "sheet", "sin", "sinh", "spin_arrow",
    "sqrt", "table", "tanh", "tint", "words", "wound",
]
