"""Charge maps for O2: the skin of a molecule, coloured by the potential of the charges of its atoms. Red with a minus is
rich in electrons, blue with a plus is poor, and all maps of the volume have one scale.

    d = chargemap(c, structure("structures/chloromethane.yaml"), {1: 0.10, 2: -0.24, ...}, at=(3, 3))
    strip(c, 1.0, 0.5, 4.0)

The charges are given by the program of the figure, by the number of the atom in the solid record (hydrogens too), and
its caption says where they come from. `charges(name)` and `places(name)` read them from data/O1/charges-o1, where they are
calculated for the molecules of extract/molecules.csv:

    chargemap(c, structure("structures/water.yaml"), charges("water"), at=(3, 3), xyz=places("water"))
The picture is a model: point charges at the nuclei, and a skin at 1.2 times the
radius of each atom. It shows where a charge would feel a pull, not how many electrons sit there.
"""

import csv
import math
import os

import numpy as np
from _o2 import POOR, RICH

from chb import molecule as mo
from chb.figlib import models, tint

RADIUS = {"H": 1.10, "B": 1.92, "C": 1.70, "N": 1.55, "O": 1.52, "F": 1.47, "Si": 2.10, "P": 1.80, "S": 1.80, "Cl": 1.75,
          "Br": 1.85, "I": 1.98}         # angstroms; they set the size of the skin and nothing else
SKIN = 1.2
STEPS = (0.02, 0.05, 0.10, 0.16, 0.24)   # charge over distance, in e/angstrom; the same steps on both sides


def _calculated(name, data="O1/charges-o1"):
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", data, "extract", "charges.csv")
    with open(path, encoding="utf-8") as f:
        rows = [r for r in csv.DictReader(f) if r["molecule"] == name]
    if not rows:
        raise KeyError(f"data/{data} has no molecule {name}")
    return rows


def charges(name, data="O1/charges-o1"):
    """The calculated charges of a molecule, {number of the atom: charge in e}, from data/O1/charges-o1 or another folder of data/."""
    return {int(r["atom"]): float(r["charge_e"]) for r in _calculated(name, data)}


def places(name, data="O1/charges-o1"):
    """The places of the same atoms, in angstroms, in the same order."""
    return [[float(r[k]) for k in "xyz"] for r in _calculated(name, data)]


def _contours(x, y, f):
    """The closed curves f = 0 round the places with f > 0, on a grid that is negative at its edge."""
    v = f.copy()
    v[v == 0] = 1e-12
    ways = {}

    def cut(a, b):
        """The point on the side between two corners of the grid, with a key that both cells of the side share."""
        a, b = min(a, b), max(a, b)
        fa, fb = v[a], v[b]
        t = fa / (fa - fb)
        return (a, b), (x[a[1]] + t * (x[b[1]] - x[a[1]]), y[a[0]] + t * (y[b[0]] - y[a[0]]))

    spot = {}
    change = (v[:-1, :-1] > 0).astype(int) + (v[1:, :-1] > 0) + (v[:-1, 1:] > 0) + (v[1:, 1:] > 0)
    for i, j in np.argwhere((change > 0) & (change < 4)):
        ring = [(i, j), (i, j + 1), (i + 1, j + 1), (i + 1, j)]
        ins, outs = [], []
        for a, b in zip(ring, ring[1:] + ring[:1]):
            if (v[a] > 0) != (v[b] > 0):
                key, p = cut(a, b)
                spot[key] = p
                (outs if v[a] > 0 else ins).append(key)
        # inside stays on the left: a curve goes from the side where it leaves the inside to the side where it comes back
        for out in outs:
            k = min(ins, key=lambda s: math.dist(spot[s], spot[out])) if len(ins) > 1 else ins[0]
            ins = [s for s in ins if s != k] or ins
            ways[out] = k
    curves = []
    while ways:
        start, k = ways.popitem()
        line = [spot[start], spot[k]]
        while k in ways:
            k = ways.pop(k)
            line.append(spot[k])
        if len(line) > 5:
            curves.append(line)
    return curves


def _area(line):
    p = np.asarray(line)
    return 0.5 * np.sum(p[:, 0] * np.roll(p[:, 1], -1) - np.roll(p[:, 0], -1) * p[:, 1])


def chargemap(c, mol, charges, at=(0.0, 0.0), turn=0.0, tilt=0.0, scale=0.5, xyz=None, balls=True, signs=(), cell=0.045, steps=STEPS):
    """The map of one molecule with its middle at `at`. charges is {number of the atom: charge in e} for the atoms of the
    solid record, numbered from 1; an atom that is not there has no charge. The sum must be the charge of the molecule. balls
    draws the sticks and balls through the skin. signs is a list of (number of an atom, "+" or "-"): the sign stands on the skin, on the outer side of that atom.
    steps are for ions only: the whole skin of an ion is far beyond the last step of the molecules, so ions have a scale of their own,
    and the caption must say so. Gives the places of the atoms on the page."""
    full, places = mo.solid(mol)
    places = np.asarray(places if xyz is None else xyz, float)
    q = np.array([charges.get(i + 1, 0.0) for i in range(len(full.atoms))])
    if abs(q.sum() - mol.charge) > 0.011:
        raise ValueError(f"the charges add up to {q.sum():.3f} and the molecule has {mol.charge}")
    p = models.view(places, turn, tilt)
    p = p - (p.max(axis=0) + p.min(axis=0)) / 2
    r = SKIN * np.array([RADIUS[a.symbol] for a in full.atoms])
    lo, hi = (p[:, :2] - r[:, None]).min(axis=0) - 0.2, (p[:, :2] + r[:, None]).max(axis=0) + 0.2
    h = cell / scale
    x, y = np.arange(lo[0], hi[0] + h, h), np.arange(lo[1], hi[1] + h, h)
    X, Y = np.meshgrid(x, y)
    d2 = (X[..., None] - p[:, 0]) ** 2 + (Y[..., None] - p[:, 1]) ** 2
    inside = (r - np.sqrt(d2)).max(axis=-1)                          # positive on the molecule
    # The front of the skin; outside the molecule the nearest rim stands for it, so that a curve goes on smoothly
    depth = np.where(d2 < r ** 2, p[:, 2] + np.sqrt(np.maximum(r ** 2 - d2, 0)), -np.inf)
    near = np.argmin(np.sqrt(d2) - r, axis=-1)
    z = np.where(np.isfinite(depth.max(axis=-1)), depth.max(axis=-1), p[near, 2])
    V = (q / np.sqrt(d2 + (z[..., None] - p[:, 2]) ** 2)).sum(axis=-1)
    at = np.asarray(at, float)

    def fill(f, colour):
        for line in sorted(_contours(x, y, f), key=lambda s: -abs(_area(s))):
            if abs(_area(line)) * scale ** 2 < 0.004:
                continue
            pts = at + scale * np.asarray(line)
            c.path(pts, color=None, closed=True, fill=colour if _area(line) > 0 else "white")

    fill(inside, "#F6F6F4")
    for sign, ink in ((-1, RICH), (1, POOR)):
        for k, s in enumerate(steps):
            fill(np.minimum(sign * V - s, 0.4 * inside), tint(ink, 0.86 - 0.15 * k))
    for line in _contours(x, y, inside):
        c.path(at + scale * np.asarray(line), color="muted", width=0.7, closed=True)
    spots = at + scale * p[:, :2]
    if balls:
        for b in full.bonds:
            c.segment(spots[b.a], spots[b.b], color="ink", width=0.7 if b.order == 1 else 1.6)
        for i, a in enumerate(full.atoms):
            c.circle(spots[i], 0.05 if a.symbol == "H" else 0.075, fill="ink", color="white", width=0.4)
    for n, s in signs:
        v = spots[n - 1] - at
        u = v / np.linalg.norm(v) if np.linalg.norm(v) > 0.05 else np.array([0.0, 1.0])
        a, b = spots[n - 1] + 0.55 * scale * r[n - 1] * u
        c.segment((a - 0.09, b), (a + 0.09, b), color="ink", width=1.3)
        if s == "+":
            c.segment((a, b - 0.09), (a, b + 0.09), color="ink", width=1.3)
    return spots


IONS = (0.20, 0.25, 0.30, 0.35, 0.40)     # the steps for ions with the charge -1, for all ions of the volume


def strip(c, x, y, w, h=0.28, words=("rich", "poor")):
    """The scale of all the maps, with its left lower corner at (x, y): red with a minus to blue with a plus."""
    n = 2 * len(STEPS) + 1
    for k in range(n):
        j = k - len(STEPS)
        colour = "#F6F6F4" if j == 0 else tint(RICH if j < 0 else POOR, 0.86 - 0.15 * (abs(j) - 1))
        c.polygon([(x + w * k / n, y), (x + w * (k + 1) / n, y), (x + w * (k + 1) / n, y + h), (x + w * k / n, y + h)],
                  fill=colour, color=None)
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], color="muted", width=0.6)
    c.text((x, y + h / 2), r"\strut " + words[0] + " $-$", pos="left", color=RICH, gap=3)
    c.text((x + w, y + h / 2), r"\strut $+$ " + words[1], pos="right", color=POOR, gap=3)


__all__ = ["IONS", "RADIUS", "STEPS", "chargemap", "charges", "places", "strip"]
