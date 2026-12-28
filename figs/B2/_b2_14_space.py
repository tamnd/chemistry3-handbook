"""Insulin on its receptor (4OGA) in one frame, for the figure of B2, Chapter 14, and for interactive/insulin-and-its-lock.

    runs()        # [(unit, chain, [(place, [x, y, z]), ...]), ...]: the pieces of each chain without a hole, in Å
    bridges()     # [((x, y, z), (x, y, z)), ...]: the three bonds between two sulfur atoms of insulin

The middle is the middle of insulin. The receptor lies to the left of insulin.
"""

import csv
from functools import cache
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data/B2/insulin-on-its-receptor/extract/alpha-carbons.csv"
BRIDGES = ((("A", 6), ("A", 11)), (("A", 7), ("B", 7)), (("A", 20), ("B", 19)))


@cache
def _rows():
    with open(DATA, newline="", encoding="utf-8") as f:
        return [(r["unit"], r["chain"], int(r["place"]), r["atom"], np.array([float(r[k]) for k in "xyz"])) for r in csv.DictReader(f)]


@cache
def _frame():
    """The middle of insulin, and three axes: from the receptor to insulin, the long way of the receptor, and the one to the reader."""
    ca = [r for r in _rows() if r[3] == "CA"]
    hormone = np.array([p for _, ch, _, _, p in ca if ch in "AB"])
    lock = np.array([p for _, ch, _, _, p in ca if ch in "EF"])
    m = hormone.mean(axis=0)
    long = np.linalg.svd(lock - lock.mean(axis=0), full_matrices=False)[2][0]
    out = m - lock.mean(axis=0)
    long = long * (1 if out @ long > 0 else -1)
    up = out - (out @ long) * long
    up /= np.linalg.norm(up)
    return m, np.array([up, -long, np.cross(up, -long)])


def _lay(p):
    m, axes = _frame()
    return axes @ (p - m)


@cache
def runs():
    out = []
    for unit, ch, n, atom, p in _rows():
        if atom != "CA":
            continue
        q = _lay(p)
        if out and out[-1][1] == ch and out[-1][2][-1][0] == n - 1:
            out[-1][2].append((n, q))
        else:
            out.append((unit, ch, [(n, q)]))
    return out


@cache
def bridges():
    s = {(ch, n): _lay(p) for _, ch, n, atom, p in _rows() if atom == "SG"}
    return [(s[a], s[b]) for a, b in BRIDGES]


assert sum(len(r[2]) for r in runs()) == 21 + 21 + 288 + 15
assert all(2.0 < np.linalg.norm(a - b) < 2.1 for a, b in bridges())
