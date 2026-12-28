"""NADH in its pocket in lactate dehydrogenase, for the figure and for interactive/nad-in-its-pocket: the places of data/B2/nadh-in-its-pocket
(entry 1I10 of the Protein Data Bank), turned so that the carrier lies from left to right with its working ring at the right.

    atoms, chain = scene()          # atoms[(unit, atom)] = (element, place), in angstrom around the middle of the carrier
    pairs = bonds(atoms)            # two atoms of one unit closer than 1.95 angstrom
"""

import csv
import math
from functools import cache

import numpy as np

FOLDER = "data/B2/nadh-in-its-pocket/extract/"
TURN = 165                            # degrees around the long axis of the carrier


def _rows(name):
    with open(FOLDER + name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _place(r):
    return np.array([float(r[k]) for k in "xyz"])


@cache
def scene(turn=TURN):
    raw = {(r["unit"] + ("" if r["unit"] in ("NADH", "guest") else " " + r["place"]), r["atom"]): (r["element"], _place(r)) for r in _rows("pocket.csv")}
    carrier = np.array([p for (u, _), (_, p) in raw.items() if u == "NADH"])
    mid = (carrier.max(0) + carrier.min(0)) / 2
    x = raw["NADH", "C4N"][1] - raw["NADH", "N6A"][1]
    x /= np.linalg.norm(x)
    y = np.cross([0.0, 0.0, 1.0], x)
    y /= np.linalg.norm(y)
    z = np.cross(x, y)
    a = math.radians(turn)
    axes = np.stack([x, math.cos(a) * y + math.sin(a) * z, math.cos(a) * z - math.sin(a) * y])
    return {k: (e, axes @ (p - mid)) for k, (e, p) in raw.items()}, np.array([axes @ (_place(r) - mid) for r in _rows("chain.csv")])


def bonds(atoms):
    keys = list(atoms)
    return [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:] if a[0] == b[0] and np.linalg.norm(atoms[a][1] - atoms[b][1]) < 1.95]


def apart(atoms, a, b):
    return float(np.linalg.norm(atoms[a][1] - atoms[b][1]))
