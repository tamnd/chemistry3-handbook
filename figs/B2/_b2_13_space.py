"""Phosphofructokinase of a bacterium (4PFK) in one frame, for the figure of B2, Chapter 13, and for interactive/two-places-one-enzyme.

    balls()       # [(chain, place), ...], one ball for each amino acid, in Å
    guests()      # [(chain, kind, [places])], kind is "F6P", "ADP" (working place) or "sign" (the second place)

The file has one chain. The other three follow from the half turns about the three axes of the crystal, which meet in the middle of the
molecule. The long axis lies across the page here: a place (x, y, z) of the file becomes (y, x, -z).
"""

import csv
from functools import cache
from pathlib import Path

import numpy as np

DATA = Path(__file__).resolve().parents[2] / "data/B2/phosphofructokinase-two-places/extract"
TURNS = ((1, 1, 1), (-1, -1, 1), (-1, 1, -1), (1, -1, -1))
KINDS = {"323": "F6P", "324": "ADP", "326": "sign"}


def _rows(name):
    with open(DATA / f"{name}.csv", newline="", encoding="utf-8") as f:
        return [(r["place"], np.array([float(r["x"]), float(r["y"]), float(r["z"])])) for r in csv.DictReader(f)]


def _lay(p, turn):
    x, y, z = p * np.array(turn)
    return np.array([y, x, -z])


@cache
def balls():
    return [(k, _lay(p, t)) for k, t in enumerate(TURNS) for _, p in _rows("chain")]


@cache
def guests():
    rows = _rows("guests")
    return [(k, kind, [_lay(p, t) for n, p in rows if n == place]) for k, t in enumerate(TURNS) for place, kind in KINDS.items()]


def middle(chain, kind):
    return next(np.mean(ps, axis=0) for k, what, ps in guests() if (k, what) == (chain, kind))


NEAREST = min(float(np.linalg.norm(middle(0, "sign") - middle(k, "F6P"))) for k in range(4))
assert len(balls()) == 4 * 319 and round(NEAREST) == 23
