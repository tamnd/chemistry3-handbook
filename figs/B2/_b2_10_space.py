"""The measured places of data/B2/chain-in-space for the figures of B2, Chapter 10, turned for the page.

    haem, thread = cytochrome(tilt=20)         # haem[(unit, atom)] = (element, place); thread = the 104 places of the chain
    thread, groups = arm()                     # the arm of Complex I; groups = {name: places of its atoms}, in angstrom around the middle
"""

import csv
import math
from functools import cache

import numpy as np

FOLDER = "data/B2/chain-in-space/extract/"


def _rows(name):
    with open(FOLDER + name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def _place(r):
    return np.array([float(r[k]) for k in "xyz"])


@cache
def cytochrome(tilt=20.0, around=0.0):
    """x lies in the plane of the haem, y is upright on it (tilted by `tilt` degrees to the reader), and z comes out of the page."""
    rows = _rows("cytochrome-c.csv")
    raw = {((r["unit"] if r["unit"] == "HEC" else r["unit"] + r["place"]), r["atom"]): (r["element"], _place(r)) for r in rows}
    fe = raw["HEC", "FE"][1]
    ring = np.array([raw["HEC", a][1] - fe for a in ("NA", "NB", "NC", "ND")])
    n = np.linalg.svd(ring)[2][2]
    if n @ (raw["HIS18", "NE2"][1] - fe) < 0:
        n = -n
    a = math.radians(around)
    x = ring[0] - (ring[0] @ n) * n
    x /= np.linalg.norm(x)
    w = np.cross(n, x)
    x = math.cos(a) * x + math.sin(a) * w
    z = np.cross(x, n)
    t = math.radians(tilt)
    axes = np.stack([x, math.cos(t) * n - math.sin(t) * z, math.cos(t) * z + math.sin(t) * n])
    return {k: (e, axes @ (p - fe)) for k, (e, p) in raw.items()}, np.array([axes @ (_place(r) - fe) for r in _rows("cytochrome-c-chain.csv")])


@cache
def arm():
    """The long axis of the arm runs from left to right, the flavin at the left."""
    chain = _rows("arm-chain.csv")
    at = np.array([_place(r) for r in chain])
    mid = at.mean(0)
    groups = {}
    for r in _rows("clusters.csv"):
        groups.setdefault((r["unit"], r["chain"], r["place"]), []).append(_place(r) - mid)
    axes = np.linalg.svd(at - mid, full_matrices=False)[2]
    if np.linalg.det(axes) < 0:
        axes[2] = -axes[2]
    groups = {k: np.array(v) @ axes.T for k, v in groups.items()}
    flavin = next(v for k, v in groups.items() if k[0] == "FMN").mean(0)
    pts = (at - mid) @ axes.T
    if flavin[0] > 0:
        s = np.array([-1, -1, 1])
        pts, groups = pts * s, {k: v * s for k, v in groups.items()}
    names = [(r["chain"], int(r["place"])) for r in chain]
    return names, pts, groups


def bonds(atoms, far=1.95):
    keys = list(atoms)
    return [(a, b) for i, a in enumerate(keys) for b in keys[i + 1:] if a[0] == b[0] and "FE" not in (a[1], b[1]) and np.linalg.norm(atoms[a][1] - atoms[b][1]) < far]
