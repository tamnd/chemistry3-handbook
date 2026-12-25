"""Counts small grids of marks in full, and writes the files in extract/. Nothing is fetched and nothing was measured.

    python fetch.py --write     writes the files
    python fetch.py --all       counts everything again and compares with the files
    python fetch.py --check     counts the parts again that need no other package, and compares them with the files

It needs Python 3.10 or later. --write and --all also need numpy, and they take some minutes. --check takes some seconds. It
counts again all of ways.csv, four-by-four.csv and heat-by-size.csv, and in mean-mark-by-size.csv the sides 2, 3 and 4 and the sheet
without end. It does not count the sides 6 and 8 again, and it does not draw the three large grids again: it only looks that
the mean marks of the sides 6 and 8 are not further from the sheet without end than that of side 4, and that each large grid is
whole and has the mean mark of CITATION.md.

A square is +1 (dark) or -1 (light). Two neighbours that agree count -1, two that differ count +1, in units of the price of a
neighbour. The edges are joined: the right neighbour of the last square of a row is the first one. A temperature is kT divided by
the price of a neighbour. The mean mark is the size of the mean of all squares, without its sign.
"""

import csv
import io
import sys
from collections import Counter
from math import cos, cosh, exp, log, log1p, pi, sinh, sqrt, tanh
from pathlib import Path

EXTRACT = Path(__file__).parent / "extract"
SIDES = (2, 3, 4, 6, 8)
TEMPERATURES = [round(1.0 + 0.1 * i, 1) for i in range(41)]
TOP = 2 / log(1 + sqrt(2))                                # Onsager's temperature for the sheet without end
LARGE = 100                                               # the side of the three large grids


# ---------------------------------------------------------------------------------------------- way by way
def ways(rows, cols):
    """How many ways have the energy e and the sum of marks m, for all pairs (e, m). A row of one line is a closed ring."""
    n = rows * cols
    grid = 1 - 2 * ((np.arange(1 << n)[:, None] >> np.arange(n)) & 1).astype(np.int16)
    grid = grid.reshape(-1, rows, cols)
    e = -(grid * np.roll(grid, -1, 2)).sum((1, 2))
    if rows > 1:
        e = e - (grid * np.roll(grid, -1, 1)).sum((1, 2))
    return Counter(zip(e.tolist(), grid.sum((1, 2)).tolist()))


def ways_plain(rows, cols):
    """The same count without numpy, one way after the other. It is quick enough up to 16 squares."""
    n = rows * cols
    pairs = [(r * cols + c, r * cols + (c + 1) % cols) for r in range(rows) for c in range(cols)]
    if rows > 1:
        pairs += [(r * cols + c, (r + 1) % rows * cols + c) for r in range(rows) for c in range(cols)]
    count = Counter()
    for way in range(1 << n):
        mark = [1 - 2 * (way >> i & 1) for i in range(n)]
        count[-sum(mark[i] * mark[j] for i, j in pairs), sum(mark)] += 1
    return count


def means(count, n, t):
    """Energy for each square, mean mark, heat capacity for each square in units of k, and the share of the two full grids."""
    q = u = v = m = 0.0
    low = min(e for e, _ in count)
    full = sum(w for (e, _), w in count.items() if e == low)
    for (e, s), w in count.items():
        f = w * exp(-(e - low) / t)
        q, u, v, m = q + f, u + f * e, v + f * e * e, m + f * abs(s)
    return u / q / n, m / q / n, (v / q - (u / q) ** 2) / t ** 2 / n, full / q


# ---------------------------------------------------------------------------------------------- square by square
def sheet(side, t):
    """The mean mark of a larger sheet: the first row is held, and the squares are added one by one.
    Rows of the table are the settings of the last `side` squares, columns the number of dark squares so far."""
    n, full = side * side, 1 << side
    bits = ((np.arange(full)[:, None] >> np.arange(side)) & 1).astype(int)
    marks = 1 - 2 * bits
    ring = (marks * np.roll(marks, -1, 1)).sum(1)
    if side == 2:
        ring = 2 * marks[:, 0] * marks[:, 1]
    k = 1 / t
    dark = np.zeros(n + 1)
    # first rows that only differ by a shift, a mirror or a turn of all marks give the same mean mark: one of each kind is enough
    kinds = Counter()
    for first in range(full):
        row = tuple(bits[first].tolist())
        same = [tuple(x ^ f for x in r[i:] + r[:i]) for r in (row, row[::-1]) for i in range(side) for f in (0, 1)]
        kinds[min(same)] += 1
    for row, double in kinds.items():
        first = sum(b << i for i, b in enumerate(row))
        table = np.zeros((full, n + 1))
        table[first, side - bits[first].sum()] = exp(k * (ring[first] - side))
        for r in range(1, side):
            for c in range(side):
                new = np.zeros_like(table)
                for old in (0, 1):
                    for now in (0, 1):
                        i = np.nonzero(bits[:, c] == old)[0]
                        j = i if old == now else i ^ (1 << c)
                        part = table[i] * exp(k * ((1 if old == now else -1) - 1))
                        if now == 0:
                            new[j, 1:] += part[:, :-1]
                        else:
                            new[j] += part
                table = new
            table *= np.exp(k * (ring - side))[:, None]
        close = np.exp(k * ((marks * marks[first]).sum(1) - side))
        dark += double * (table * close[:, None]).sum(0)
    return float(sum(p * abs(2 * i - n) for i, p in enumerate(dark / dark.sum())) / n)


def sum_over_ways(rows, cols, k):
    """The logarithm of the sum over all ways of a sheet with joined edges, by the formula of Bruria Kaufman (1949)."""
    g = []
    for r in range(2 * cols):
        if r == 0:
            g.append(2 * k + log(tanh(k)))
        else:
            c = cosh(2 * k) * cosh(2 * k) / sinh(2 * k) - cos(pi * r / cols)
            g.append(log(c + sqrt(c * c - 1)))
    x = [rows * v / 2 for v in g]

    def product(values, minus):
        s, sign = 0.0, 1
        for v in values:
            a = abs(v)
            if minus:
                s += a + log1p(-exp(-2 * a)) if a > 1e-12 else -1e9
                sign = -sign if v < 0 else sign
            else:
                s += a + log1p(exp(-2 * a))
        return s, sign
    terms = [product(x[1::2], False), product(x[1::2], True), product(x[0::2], False), product(x[0::2], True)]
    top = max(s for s, _ in terms)
    # the last term has the sign of sinh(rows * g_0 / 2), which is plus below the change
    total = sum(sign * exp(s - top) for s, sign in terms)
    return rows * cols / 2 * log(2 * sinh(2 * k)) - log(2) + top + log(total)


def heat(side, t, d=1e-3):
    """The heat capacity for each square in units of k, from the second slope of the logarithm of the sum."""
    k = 1 / t
    a, b, c = (sum_over_ways(side, side, k + i * d) for i in (-1, 0, 1))
    return k * k * (a - 2 * b + c) / d ** 2 / side ** 2


def endless(t):
    """The mean mark of the sheet without end (Onsager, Yang)."""
    return (1 - sinh(2 / t) ** -4) ** 0.125 if t < TOP else 0.0


# ---------------------------------------------------------------------------------------------- one large sheet by chance
def large(t, sweeps, seed, start):
    """A sheet of LARGE x LARGE after many rounds of the rule of Metropolis, half of the squares at a time like a chess board."""
    rnd = np.random.default_rng(seed)
    s = np.ones((LARGE, LARGE), int) if start else rnd.choice((-1, 1), (LARGE, LARGE))
    board = np.indices(s.shape).sum(0) % 2
    for _ in range(sweeps):
        for colour in (0, 1):
            price = 2 * s * sum(np.roll(s, d, a) for d in (1, -1) for a in (0, 1))
            s = np.where((board == colour) & (rnd.random(s.shape) < np.exp(-np.maximum(price, 0) / t)), -s, s)
    return s


# ---------------------------------------------------------------------------------------------- the files
def way_rows(small):
    return [(name, e, m, w) for name, c in small.items() for (e, m), w in sorted(c.items())]


def four_rows(count):
    return [(t, *(f"{x:.5f}" for x in means(count, 16, t))) for t in TEMPERATURES]


def heat_rows():
    fine = [round(1.5 + 0.02 * i, 2) for i in range(101)]
    return [(t, *(f"{heat(side, t):.4f}" for side in (4, 8, 16, 32))) for t in fine]


HEADS = {
    "ways.csv": ("grid", "energy", "sum_of_marks", "ways"),
    "four-by-four.csv": ("kT_over_price", "energy_per_square", "mean_mark", "heat_capacity_over_k", "share_all_agree"),
    "mean-mark-by-size.csv": ("kT_over_price", *(f"side_{s}" for s in SIDES), "without_end"),
    "heat-by-size.csv": ("kT_over_price", "side_4", "side_8", "side_16", "side_32"),
    "three-large-grids.csv": ("kT_over_price", "row", "squares"),
}
GRIDS = {"ring of 4": (1, 4), "3 x 3": (3, 3), "4 x 4": (4, 4)}


def files():
    small = {name: ways(*size) for name, size in GRIDS.items()}
    yield "ways.csv", way_rows(small)
    yield "four-by-four.csv", four_rows(small["4 x 4"])
    yield "mean-mark-by-size.csv", [(t, *(f"{sheet(side, t):.5f}" for side in SIDES), f"{endless(t):.5f}") for t in TEMPERATURES]
    yield "heat-by-size.csv", heat_rows()
    rows = []
    for t, sweeps, seed, start in ((2.0, 2000, 13, True), (2.27, 20000, 14, False), (3.5, 2000, 15, False)):
        s = large(t, sweeps, seed, start)
        rows += [(t, i + 1, "".join("#" if v > 0 else "." for v in row)) for i, row in enumerate(s)]
    yield "three-large-grids.csv", rows


def text(name, rows):
    out = io.StringIO()
    w = csv.writer(out, lineterminator="\n")
    w.writerow(HEADS[name])
    w.writerows(rows)
    return out.getvalue()


def kept(name):
    path = EXTRACT / name
    return path.read_text(encoding="utf-8") if path.exists() else ""


def check():
    """The faults that a count without numpy finds."""
    small = {name: ways_plain(*size) for name, size in GRIDS.items()}
    for name, rows in (("ways.csv", way_rows(small)), ("four-by-four.csv", four_rows(small["4 x 4"])), ("heat-by-size.csv", heat_rows())):
        if kept(name) != text(name, rows):
            yield f"different: {name}"
    name = "mean-mark-by-size.csv"
    head, *rows = csv.reader(io.StringIO(kept(name))) if kept(name) else [()]
    if tuple(head) != HEADS[name] or [r[0] for r in rows] != [str(t) for t in TEMPERATURES]:
        yield f"{name}: other columns or temperatures"
    else:
        count = {2: ways_plain(2, 2), 3: small["3 x 3"], 4: small["4 x 4"]}
        for t, row in zip(TEMPERATURES, rows):
            want = [f"{means(count[side], side * side, t)[1]:.5f}" for side in (2, 3, 4)] + [f"{endless(t):.5f}"]
            if row[1:4] + row[6:] != want:
                yield f"{name}: different at {t}"
            four, six, eight, end = (float(x) for x in row[3:])
            if max(abs(six - end), abs(eight - end)) > abs(four - end) + 2e-5:
                yield f"{name}: side 6 or 8 is further from the sheet without end than side 4 at {t}"
    name = "three-large-grids.csv"
    head, *rows = csv.reader(io.StringIO(kept(name))) if kept(name) else [()]
    if tuple(head) != HEADS[name] or [r[:2] for r in rows] != [[t, str(i + 1)] for t in ("2.0", "2.27", "3.5") for i in range(LARGE)]:
        yield f"{name}: other columns, temperatures or rows"
        return
    for t, want in (("2.0", "0.909"), ("2.27", "0.416"), ("3.5", "0.018")):
        squares = "".join(r[2] for r in rows if r[0] == t)
        mark = abs(squares.count("#") - squares.count(".")) / LARGE ** 2
        if len(squares) != LARGE ** 2 or set(squares) != {"#", "."} or f"{mark:.3f}" != want:
            yield f"{name}: the grid at {t} has the mean mark {mark:.3f}, not {want}"


def main():
    global np
    if "--check" in sys.argv:
        bad = list(check())
    elif "--write" in sys.argv or "--all" in sys.argv:
        import numpy as np
        bad = []
        for name, rows in files():
            if "--write" in sys.argv:
                EXTRACT.mkdir(exist_ok=True)
                (EXTRACT / name).write_text(text(name, rows), encoding="utf-8")
            elif kept(name) != text(name, rows):
                bad.append(f"different: {name}")
    else:
        sys.exit(__doc__)
    print(*bad, sep="\n", end="\n" if bad else "")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
