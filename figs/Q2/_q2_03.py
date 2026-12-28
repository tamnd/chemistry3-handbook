"""Shared by the figures of Q2, Chapter 3: the ladder of water, the bells of the sets, the marks of the four families, and the copies of the function of
the hydrogen atom.

The numbers come from data/Q2/water-ladder, set-trials and two-waters. The page, the colours and the tables are those of _q2.py and _q2_02.py.
"""

import math

import numpy as np
from _q2 import BACK, BAD, FORCE, GOOD, HF, HYBRID, INK, MEASURED, SLOPE, STRUT, WAVE, bar, box, by_others, card, computed, frame, lines, measured, num, page, tint
from _q2_02 import FULL, KJ, molecule, printed, structure, table, tens

from chb.figlib import FILL, MAIN, MARK, figure, models

WIDE = FORCE                    # sets with wide functions, and the error of a set
PM = 52.917721                  # pm for one bohr
SET = {"sto-3g": "STO-3G", "3-21g": "3-21G", "6-31g": "6-31G", "6-31g*": "6-31G*", "6-31g**": "6-31G**", "6-311++g**": "6-311++G**", "cc-pvdz": "cc-pVDZ",
       "cc-pvtz": "cc-pVTZ", "cc-pvqz": "cc-pVQZ", "cc-pv5z": "cc-pV5Z", "aug-cc-pvdz": "aug-cc-pVDZ", "aug-cc-pvtz": "aug-cc-pVTZ", "aug-cc-pvqz": "aug-cc-pVQZ",
       "def2-svp": "def2-SVP", "def2-tzvp": "def2-TZVP", "def2-tzvpd": "def2-TZVPD", "def2-qzvp": "def2-QZVP"}
POPLE = ("sto-3g", "3-21g", "6-31g", "6-31g*", "6-31g**", "6-311++g**")
DUNNING = ("cc-pvdz", "cc-pvtz", "cc-pvqz", "cc-pv5z")
AUG = ("aug-cc-pvdz", "aug-cc-pvtz")
DEF2 = ("def2-svp", "def2-tzvp", "def2-qzvp")
COPIES = {1: ((0.2709498,), (1.0,)), 2: ((0.15162322, 0.85181812), (0.6789133, 0.43012874)),
          3: ((0.10981772, 0.40577225, 2.22766742), (0.44463574, 0.53532747, 0.15432844))}          # best overlap with exp(-r), found by our own search


def ladder():
    """set: functions, energy in hartree, dipole moment in debye."""
    return {r["set"]: (int(r["functions"]), float(r["energy_Eh"]), float(r["dipole_D"])) for r in table("water-ladder", "ladder")}


def bell(g, r):
    return (2 * g / math.pi) ** 0.75 * np.exp(-g * np.asarray(r, float) ** 2)


def copy_of(n, r):
    """The best copy from n bells, on a scale on which the function of hydrogen has the height 1 at the nucleus."""
    return math.sqrt(math.pi) * sum(w * bell(g, r) for g, w in zip(*COPIES[n], strict=True))


def cells(side, radius=5.0, at=0.0):
    """The squares of a grid whose centre lies inside a circle. `at` is the place of the centre of the circle, in sides of a square."""
    n = int(radius / side) + 2
    return [((i - at) * side, (j - at) * side) for i in range(-n, n) for j in range(-n, n)
            if ((i + 0.5 - at) ** 2 + (j + 0.5 - at) ** 2) * side ** 2 < radius ** 2]


def lobes(c, x, y, kind, r=0.34, plus=HYBRID, minus=FORCE, layer=MAIN):
    """A small cloud with the signs of a function of the kind s, p, d, f or g."""
    k = "spdfg".index(kind)
    if k == 0:
        c.circle((x, y), 0.62 * r, color=plus, fill=tint(plus, 0.55), width=0.7, layer=layer)
        return
    for i in range(2 * k):
        a0 = math.pi * i / k + math.pi / 2
        t = np.linspace(-math.pi / (2 * k), math.pi / (2 * k), 21)
        s = r * np.cos(k * t) ** 0.8
        col = plus if i % 2 == 0 else minus
        c.polygon(np.stack([x + s * np.cos(a0 + t), y + s * np.sin(a0 + t)], axis=1), color=col, fill=tint(col, 0.55), width=0.6, layer=layer)


def pair(c, at, scale, which=(1, 2), turn=0, tilt=12):
    """Draw the molecules of the pair and give back the places of the six atoms on the page: O, H, H of the giver, O, H, H of the taker."""
    water, r = structure("structures/water.yaml"), table("two-waters", "shape")
    p = np.array([[float(x[k + "_angstrom"]) for k in "xyz"] for x in r])
    p = p - p.mean(axis=0)
    for m in which:
        molecule(c, water, turn=turn, tilt=tilt, scale=scale, at=at, xyz=p[3 * (m - 1):3 * m])
    return [np.asarray(at) + scale * np.asarray(models.view(q, turn, tilt))[:2] for q in p], p


def boxes(c, at, k, values, steps, plus=WAVE, minus=HYBRID, window=(-1.5, 1.5, -1.0, 1.6)):
    """A map in boxes of 0.1 angstrom. `values` is {(x, z): v}. The colour has one shade for each number of `steps` that the size of v reaches. Equal neighbours of a row are one piece."""
    x0, x1, z0, z1 = window
    lines_of = {}
    for (x, z), v in values.items():
        if x0 - 0.01 < x < x1 + 0.01 and z0 - 0.01 < z < z1 + 0.01:
            lines_of.setdefault(z, []).append((x, (1 if v > 0 else -1) * sum(abs(v) >= s for s in steps)))
    for z, row in lines_of.items():
        row.sort()
        start = 0
        for i in range(1, len(row) + 1):
            if i == len(row) or row[i][1] != row[start][1]:
                shade = row[start][1]
                if shade:
                    a, b = at[0] + k * (row[start][0] - 0.05), at[0] + k * (row[i - 1][0] + 0.05)
                    low, high = at[1] + k * (z - 0.05), at[1] + k * (z + 0.05)
                    c.polygon([(a, low), (b, low), (b, high), (a, high)], color=None, fill=tint(plus if shade > 0 else minus, 0.92 - 0.8 * abs(shade) / len(steps)), layer=FILL)
                start = i


def skeleton(c, at, k, signs=True):
    """The three nuclei of water in the plane of the maps, the hydrogens on top, with their signs."""
    half = math.radians(104.48 / 2)
    h = [(at[0] + s * k * 0.9578 * math.sin(half), at[1] + k * 0.9578 * math.cos(half)) for s in (-1, 1)]
    for p, w in ((at, "O"), (h[0], "H"), (h[1], "H")):
        c.point(p, color=INK, r=1.4)
        if signs:
            c.text(p, STRUT + w, pos="below" if w == "O" else "above", gap=1.5, size="small")


__all__ = ["AUG", "BACK", "BAD", "COPIES", "DEF2", "DUNNING", "FILL", "FORCE", "FULL", "GOOD", "HF", "HYBRID", "INK", "KJ", "MAIN", "MARK", "MEASURED", "PM", "POPLE",
           "SET", "SLOPE", "STRUT", "WAVE", "WIDE", "bar", "bell", "box", "boxes", "by_others", "card", "cells", "computed", "copy_of", "figure", "frame", "ladder", "lines", "lobes",
           "math", "measured", "molecule", "np", "num", "page", "pair", "printed", "skeleton", "structure", "table", "tens", "tint"]
