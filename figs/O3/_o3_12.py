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


def shakes(seed=1212, runs=10):
    """For each string ten counts of shakes until the balls hold, thrown by a program."""
    g = np.random.default_rng(seed)
    return [[int(v) for v in g.geometric(hold(s), runs)] for s in STRINGS]


def crowd(hall=400.0, rope=1.0):
    """People in a hall that give one person as many partners within the reach of the rope as the rope does."""
    return hall / (math.pi * rope ** 2)


def pocket():
    """The chain and the two side chains of the empty lysozyme, as lists of rows."""
    return rows("O3", "empty-lysozyme", "extract", "chain.csv"), rows("O3", "empty-lysozyme", "extract", "pocket.csv")


__all__ = ["BALL", "BOX", "BUFFER", "HUDSON", "HUDSON_KW", "KW", "R", "STRINGS", "acids", "bend", "bronsted", "crowd", "factor", "fits", "hold", "hudson", "line", "lowest",
           "pocket", "roads", "rows", "shakes", "total"]

if __name__ == "__main__":
    assert abs(lowest()[0] - 4.638) < 0.001 and abs(bronsted()[0] - 0.739) < 0.001
    print(lowest(), lowest(kw=KW), [bronsted(i) for i in range(3)], [1 / hold(s) for s in STRINGS], shakes(), crowd())
