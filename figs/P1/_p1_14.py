"""Shared by the figures of P1, Chapter 14: the colours, the table of boiling points, and the numbers of the text.

The same thing has the same colour in each figure: a pull between two molecules is a teal dashed line, cold is blue, hot is
orange. The boiling points are read from data/P1/rossini-1952.
"""

import csv
import math
import os
import random

import numpy as np

from chb.figlib import chem as ch

PULL = "#0F6868"         # a pull between two molecules, always dashed
COLD, HOT = "#1D4ED8", "#B45309"
R = 8.31446261815324e-3  # kJ/(mol K)
KCAL = 4.184             # kJ
OH, CC, CO, CH = 463.5, 330.8, 327.4, 415.8       # kJ/mol, the price list of Chapter 9
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")


def _table():
    """{name: (formula, K, degrees Celsius, kJ/mol or None)}"""
    with open(os.path.join(ROOT, "data", "P1", "rossini-1952", "extract", "boiling-points.csv"), encoding="utf-8") as f:
        return {r["name"]: (r["formula"], float(r["T_K"]), float(r["t_C"]),
                            float(r["dH_kcal_mol"]) * KCAL if r["dH_kcal_mol"] else None) for r in csv.DictReader(f)}


BOIL = _table()


def kelvin(name):
    return BOIL[name][1]


def celsius(name):
    return BOIL[name][2]


def heat(name):
    """The heat of boiling in kJ/mol."""
    return BOIL[name][3]


# The numbers of Section 14.1.
WATER_M, STEAM = 18.015, 0.033175                 # g/mol, and mol/L of steam at 373.12 K and 1.01325 bar (WebBook)
assert round(heat("water"), 1) == 40.7 and round(100 * heat("water") / (2 * OH), 1) == 4.4
assert round(STEAM * WATER_M, 3) == 0.598
_RT = 0.0831446262 * 373.12                       # L bar/mol
assert [round(M * 1.01325 / _RT, 3) for M in (WATER_M / 3, WATER_M / 1.5, WATER_M)] == [0.196, 0.392, 0.588]
assert round(STEAM * WATER_M * _RT / 1.01325, 1) == 18.3
assert round(53.197 / STEAM, -2) == 1600 and round((53.197 / STEAM) ** (1 / 3)) == 12
assert round(CC + 5 * CH + CO + OH, 1) == 3200.7 and round(2 * CO + 6 * CH, 1) == 3149.6
assert round(celsius("ethanol") - celsius("dimethyl ether"), 1) == 103.3
assert (round(heat("ethanol"), 1), round(heat("dimethyl ether"), 1)) == (38.6, 21.5)


def pull(c, p, q, width=1.3, **kw):
    """The pull between two molecules: a dashed line."""
    c.segment(p, q, color=PULL, width=width, dash="dashed", **kw)


def spread(n, box, apart, seed, hole=None):
    """n places in a box, no two nearer than `apart`, and none in the hole (x, y, r)."""
    rnd, out, tries = random.Random(seed), [], 0
    x0, y0, x1, y1 = box
    while len(out) < n:
        p = (rnd.uniform(x0, x1), rnd.uniform(y0, y1))
        if all(math.dist(p, q) > apart for q in out) and not (hole and math.dist(p, hole[:2]) < hole[2]):
            out.append(p)
        tries += 1
        if tries > 200000:
            raise ValueError("no room for so many")
    return out


def packed(box, apart, seed, hole=None):
    """Places that fill a box as a liquid does: near each other and without order. A random start is pushed apart."""
    rng, (x0, y0, x1, y1) = np.random.default_rng(seed), box
    area = (x1 - x0) * (y1 - y0) - (math.pi * hole[2] ** 2 if hole else 0)
    n = round(1.02 * area / (0.866 * apart ** 2))
    p = rng.uniform((x0, y0), (x1, y1), (n, 2))
    for _ in range(600):
        d = p[:, None] - p[None]
        r = np.hypot(d[..., 0], d[..., 1]) + np.eye(n) * 9e9
        p += (d / r[..., None] * np.clip(apart - r, 0, None)[..., None]).sum(1) * 0.35
        if hole:
            e = p - np.array(hole[:2])
            s = np.hypot(*e.T)
            p += e / s[:, None] * np.clip(hole[2] - s, 0, None)[:, None]
        p = np.clip(p, (x0, y0), (x1, y1))
    return [tuple(q) for q in p]


def waters(c, places, r, seed, show="none"):
    """A molecule of water at each place, turned at random."""
    rnd = random.Random(seed)
    for p in places:
        ch.molecule(c, p, "H2O", r=r, turn=360 * rnd.random(), show=show)


# The numbers of Section 14.2.
NA, HC = 6.02214076e23, 1.98644586e-23             # 1/mol, and J cm: 1 cm^-1 in joule
R0 = 376.2                                         # pm, two argon atoms (Patkowski and Szalewicz 2010)
EPS = 99.351 * HC * NA / 1000                      # kJ/mol, the depth of their valley
assert round(EPS, 2) == 1.19 and round(6 * EPS, 1) == 7.1 and round(heat("argon"), 1) == 6.5


def well(r, r0=R0, eps=EPS):
    """The energy of two atoms by the form of Lennard-Jones, in kJ/mol."""
    q = (r0 / r) ** 6
    return eps * (q * q - 2 * q)


assert round(-100 * well(2 * R0) / EPS, 1) == 3.1 and abs(well(R0) + EPS) < 1e-12 and well(0.87 * R0) > 0


def antoine(a, b, c, bar=1.01325):
    """The temperature in kelvin where the vapour has this pressure."""
    return b / (a - math.log10(bar)) - c


BR2, I2 = antoine(2.94529, 638.258, -115.144), antoine(3.36429, 1039.159, -146.589)    # Stull 1947, in the WebBook
assert (round(BR2 - 273.15, 1), round(I2 - 273.15, 1)) == (59.1, 182.8)
ELECTRONS = {"helium": 2, "neon": 10, "argon": 18, "krypton": 36, "xenon": 54, "radon": 86}
NOBLE = [(n, 27.10 if g == "neon" else kelvin(g)) for g, n in ELECTRONS.items()]       # neon: WebBook, fluid properties
HALOGENS = [(18, kelvin("fluorine")), (34, kelvin("chlorine")), (70, BR2), (106, I2)]
CHAIN = ["methane", "ethane", "propane", "butane", "pentane", "hexane", "heptane", "octane", "nonane"]
STEPS = [round(celsius(b) - celsius(a), 1) for a, b in zip(CHAIN, CHAIN[1:], strict=False)]
assert STEPS == [72.9, 46.6, 41.6, 36.6, 32.7, 29.7, 27.2, 25.1]
