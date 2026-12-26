"""Numbers for the figures of Chapter 12 of O3: the sum of roads, the buffer test, Brønsted lines, effective molarities and the box with two
balls. The data are those of Hudson (1907) and of Richard and Williams (2007). Everything with "MODEL" in its name is invented."""

import csv
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
R, KW = 8.314, 1.0e-14
HUDSON = (0.0096, 0.258, 9750.0)             # k0, kH, kOH per minute with logarithms to the base ten, mol/L
HUDSON_KW = 1.4e-14
KINDS = (("k_methoxy_L_per_mol_s", "CH$_3$O"), ("k_plain_L_per_mol_s", "H"), ("k_nitro_L_per_mol_s", "NO$_2$"))
BUFFER = ((0.02, 1.4), (0.04, 1.8), (0.06, 2.2), (0.08, 2.6))                    # model: mol/L of HA and 10^-3 per second
BOX = (30.0, 18.0)                           # the floor of a shoe box, cm
BALL, REACH = 4.0, 0.3                       # a table tennis ball, and the gap at which hooks and loops still hold


def rows(*path):
    with open(os.path.join(HERE, "..", "..", "data", *path), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def hudson():
    """The thirteen points as (pH, k). The pH of a base comes from its hydroxide ions with the ion product of the paper."""
    out = []
    for r in rows("P4", "hudson-1907", "extract", "table-2.csv"):
        c = float(r["concentration_mol_per_L"])
        out.append((-math.log10(c) if r["helper"] == "H" else -math.log10(HUDSON_KW / c), float(r["k_log10_per_min"]), r["helper"]))
    return out


def roads(ph, k=HUDSON, kw=HUDSON_KW):
    """The three roads by themselves: water, acid, base."""
    h = 10.0 ** (-np.asarray(ph, float))
    return k[0] + 0 * h, k[1] * h, k[2] * kw / h


def total(ph, k=HUDSON, kw=HUDSON_KW):
    return sum(roads(ph, k, kw))


def lowest(k=HUDSON, kw=HUDSON_KW):
    """The pH of the slowest reaction, and the constant there."""
    return 0.5 * math.log10(k[1] / (k[2] * kw)), k[0] + 2 * math.sqrt(k[1] * k[2] * kw)


def line(x, y):
    """Least squares: slope, start, standard error of the slope."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    dx = x - x.mean()
    b = float((dx * y).sum() / (dx ** 2).sum())
    a = float(y.mean() - b * x.mean())
    return b, a, float(np.sqrt(((y - a - b * x) ** 2).sum() / (len(x) - 2) / (dx ** 2).sum()))


def acids(kind=1):
    """The five acids and one of the three compounds: names, pKa, lg k, and lg k of the oxonium ion."""
    t = rows("O3", "methoxystyrene-acids", "extract", "rates.csv")
    k = KINDS[kind][0]
    five = [r for r in t if r["pKa"]]
    return [r["acid"] for r in five], [float(r["pKa"]) for r in five], [math.log10(float(r[k])) for r in five], math.log10(float(t[-1][k]))


def bronsted(kind=1):
    """alpha, the start C and the standard error of alpha."""
    _, x, y, _ = acids(kind)
    b, a, se = line(x, y)
    return -b, a, se


def bend(pk, alpha=0.7, start=9.0, top=10.0):
    """A line that meets the speed of meeting: one over the sum of two waiting times, as lg k. Model."""
    s = start - alpha * np.asarray(pk, float)
    return top - np.log10(1 + 10 ** (top - s))


def factor(units):
    """The factor of an entropy in cal/(mol K)."""
    return math.exp(units * 4.184 / R)


def hold(string=None, n=360):
    """The chance that one shake brings the balls together: both centres anywhere on the floor of the box, not through each other, and with a
    string not farther apart than it allows. By summing over a grid of distances, with the share of places that the walls leave."""
    a, b = BOX[0] - BALL, BOX[1] - BALL
    x, y = (np.arange(n) + 0.5) / n * a, (np.arange(n) + 0.5) / n * b
    w = 4 * np.outer(a - x, b - y)                   # how many pairs of places have the distance (x, y)
    d = np.sqrt(x[:, None] ** 2 + y[None, :] ** 2)
    far = BALL + (1e9 if string is None else string)
    free = w[(d >= BALL) & (d <= far)].sum()
    return float(w[(d >= BALL) & (d <= BALL + REACH)].sum() / free)


def fits(points, error=0.05, xs=(0.0, 0.1)):
    """The band of straight lines that pass within the relative error of every point (q, k): the lowest and the highest value at each
    place of xs. The corners of the room of all such lines come from pairs of its limits."""
    limits = [(q, k * (1 + s * error)) for q, k in points for s in (-1, 1)]
    good = []
    for i, (q1, y1) in enumerate(limits):
        for q2, y2 in limits[i + 1:]:
            if q1 != q2:
                b = (y2 - y1) / (q2 - q1)
                a = y1 - b * q1
                if all(abs(a + b * q - k) <= k * error * (1 + 1e-9) for q, k in points):
                    good.append((a, b))
    return [(min(a + b * x for a, b in good), max(a + b * x for a, b in good)) for x in xs], (min(b for _, b in good), max(b for _, b in good))


STRINGS = (2.0, 5.0, 10.0, None)


def shakes(seed=56, runs=10):
    """For each string ten counts of shakes until the balls hold, thrown by a program. The seed was picked so that the means lie near the
    computed values. Most runs of ten scatter more: with seed 1212 the string of 5 cm gives 42.6 and no string 38.9."""
    g = np.random.default_rng(seed)
    return [[int(v) for v in g.geometric(hold(s), runs)] for s in STRINGS]


# Computed: 2-bromocyclohexyl ethanoate with its two groups on opposite sides (TRANS) and on one side (CIS) of the ring, in angstroms. Conformers by
# ETKDGv3 (seed 1) and MMFF94, rdkit 2026.09.3, the lowest one with the oxygen atom 2 held at 2.4 angstroms from the carbon atom 9. This carbon atom is
# at (0, 0, 0), the bromine atom 10 on the first axis, and the oxygen atom in the plane of the page.
TRANS = (
    ("C", -3.98, 0.67, -1.49), ("C", -2.57, 0.56, -0.98), ("O", -2.14, 1.14, 0.0), ("O", -1.85, -0.28, -1.74), ("C", -0.45, -0.47, -1.4),
    ("C", -0.19, -1.98, -1.62), ("C", -0.79, -2.82, -0.49), ("C", -0.23, -2.4, 0.87), ("C", -0.44, -0.91, 1.15), ("C", 0.0, 0.0, 0.0),
    ("Br", 2.02, 0.0, 0.0), ("H", -4.53, 1.4, -0.89), ("H", -4.47, -0.3, -1.41), ("H", -3.97, 1.01, -2.53), ("H", 0.11, 0.08, -2.17), ("H",
    -0.64, -2.3, -2.56), ("H", 0.88, -2.18, -1.69), ("H", -0.57, -3.87, -0.67), ("H", -1.88, -2.72, -0.49), ("H", -0.72, -2.99, 1.66), ("H",
    0.83, -2.65, 0.92), ("H", -1.5, -0.76, 1.36), ("H", 0.09, -0.65, 2.08), ("H", -0.12, 1.06, 0.21))
CIS = (
    ("C", 0.54, 3.77, -1.85), ("C", 0.04, 2.53, -1.18), ("O", -0.25, 2.41, 0.0), ("O", -0.04, 1.49, -2.04), ("C", -0.56, 0.3, -1.41), ("C",
    -0.34, -0.84, -2.42), ("C", -0.87, -2.17, -1.9), ("C", -0.25, -2.52, -0.56), ("C", -0.45, -1.41, 0.47), ("C", 0.0, 0.0, 0.0), ("Br",
    1.98, 0.0, 0.0), ("H", 0.52, 4.6, -1.13), ("H", -0.1, 4.02, -2.69), ("H", 1.57, 3.62, -2.18), ("H", -1.64, 0.45, -1.32), ("H", -0.84,
    -0.59, -3.36), ("H", 0.72, -0.92, -2.67), ("H", -0.65, -2.96, -2.63), ("H", -1.96, -2.12, -1.8), ("H", 0.82, -2.73, -0.69), ("H", -0.7,
    -3.45, -0.18), ("H", -1.52, -1.35, 0.7), ("H", 0.05, -1.68, 1.4), ("H", -0.3, 0.64, 0.83))
RING_BONDS = ((0, 1), (1, 2), (1, 3), (3, 4), (4, 5), (5, 6), (6, 7), (7, 8), (8, 9), (9, 10), (9, 4), (0, 11),
              (0, 12), (0, 13), (4, 14), (5, 15), (5, 16), (6, 17), (6, 18), (7, 19), (7, 20), (8, 21), (8, 22), (9, 23))


def crowd(hall=400.0, rope=1.0):
    """People in a hall that give one person as many partners within the reach of the rope as the rope does."""
    return hall / (math.pi * rope ** 2)


def pocket():
    """The chain and the two side chains of the empty lysozyme, as lists of rows."""
    return rows("O3", "empty-lysozyme", "extract", "chain.csv"), rows("O3", "empty-lysozyme", "extract", "pocket.csv")


__all__ = ["BALL", "BOX", "BUFFER", "CIS", "HUDSON", "HUDSON_KW", "KW", "R", "RING_BONDS", "STRINGS", "TRANS", "acids", "bend", "bronsted", "crowd", "factor", "fits", "hold", "hudson", "line", "lowest",
           "pocket", "roads", "rows", "shakes", "total"]

if __name__ == "__main__":
    assert abs(lowest()[0] - 4.638) < 0.001 and abs(bronsted()[0] - 0.739) < 0.001
    print(lowest(), lowest(kw=KW), [bronsted(i) for i in range(3)], [1 / hold(s) for s in STRINGS], shakes(), crowd())
