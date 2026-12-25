"""Counts small grids of marks in full, and writes the files in extract/. Nothing is fetched and nothing was measured.

    python fetch.py --write     writes the files
    python fetch.py --check     counts again and compares with the files

It needs Python 3.10 or later and numpy. The whole count takes some minutes.

A square is +1 (dark) or -1 (light). Two neighbours that agree count -1, two that differ count +1, in units of the price of a
neighbour. The edges are joined: the right neighbour of the last square of a row is the first one. A temperature is kT divided by
the price of a neighbour. The mean mark is the size of the mean of all squares, without its sign.
"""

import csv
import io
import sys
from collections import Counter
from math import cosh, exp, log, log1p, sinh, sqrt
from pathlib import Path

import numpy as np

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
            g.append(2 * k + log(np.tanh(k)))
        else:
            c = cosh(2 * k) * cosh(2 * k) / sinh(2 * k) - np.cos(np.pi * r / cols)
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
def files():
    small = {"ring of 4": ways(1, 4), "3 x 3": ways(3, 3), "4 x 4": ways(4, 4)}
    rows = [(name, e, m, w) for name, c in small.items() for (e, m), w in sorted(c.items())]
    yield "ways.csv", ("grid", "energy", "sum_of_marks", "ways"), rows
    table = []
    for t in TEMPERATURES:
        u, m, c, full = means(small["4 x 4"], 16, t)
        table.append((t, f"{u:.5f}", f"{m:.5f}", f"{c:.5f}", f"{full:.5f}"))
    yield "four-by-four.csv", ("kT_over_price", "energy_per_square", "mean_mark", "heat_capacity_over_k", "share_all_agree"), table
    rows = [(t, *(f"{sheet(side, t):.5f}" for side in SIDES), f"{endless(t):.5f}") for t in TEMPERATURES]
    yield "mean-mark-by-size.csv", ("kT_over_price", *(f"side_{s}" for s in SIDES), "without_end"), rows
    fine = [round(1.5 + 0.02 * i, 2) for i in range(101)]
    rows = [(t, *(f"{heat(side, t):.4f}" for side in (4, 8, 16, 32))) for t in fine]
    yield "heat-by-size.csv", ("kT_over_price", "side_4", "side_8", "side_16", "side_32"), rows
    rows = []
    for t, sweeps, seed, start in ((2.0, 2000, 13, True), (2.27, 20000, 14, False), (3.5, 2000, 15, False)):
        s = large(t, sweeps, seed, start)
        rows += [(t, i + 1, "".join("#" if v > 0 else "." for v in row)) for i, row in enumerate(s)]
    yield "three-large-grids.csv", ("kT_over_price", "row", "squares"), rows


def main():
    write = "--write" in sys.argv
    if not write and "--check" not in sys.argv:
        sys.exit(__doc__)
    bad = 0
    for name, head, rows in files():
        out = io.StringIO()
        w = csv.writer(out, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)
        path = EXTRACT / name
        if write:
            EXTRACT.mkdir(exist_ok=True)
            path.write_text(out.getvalue(), encoding="utf-8")
        elif not path.exists() or path.read_text(encoding="utf-8") != out.getvalue():
            print("different:", name)
            bad = 1
    sys.exit(bad)


if __name__ == "__main__":
    main()
