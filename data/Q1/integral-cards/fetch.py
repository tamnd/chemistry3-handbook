#!/usr/bin/env python3
"""The cards of integrals of Chapter 13 of volume Q1, and the rounds of the self-consistent calculation with them.

Nothing is downloaded, and only the standard library is used. Each function is a fixed mixture of three bells.

usage:
  python fetch.py --make    compute extract/cards.csv and extract/rounds.csv
  python fetch.py --check   compute both again and compare them with the files, and check the numbers that the chapter prints
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BELLS = ((2.227660584, 0.154328967), (0.405771156, 0.535328142), (0.109818, 0.444634542))     # the fit to exp(-r)
MOLECULES = {                                     # charge numbers, exponents of the two functions, distances in bohr
    "HeH+": ((2, 1), (2.0925, 1.24), (1.4632,)), "H2": ((1, 1), (1.24, 1.24), (1.0, 1.4, 2.0, 5.0)),
    "He2++": ((2, 2), (2.0925, 2.0925), (1.2, 1.3, 1.4, 4.0))}
NAMES = ("S", "T11", "T12", "T22", "H11", "H12", "H22", "11|11", "22|22", "11|22", "12|12", "11|12", "22|12")
STARTS = {"no push": (0, 0), "both at the helium": (1, 0), "both at the hydrogen": (0, 1), "equal parts": (1, 1), "minus sign": (1, -1)}
ROUNDS = 9


def f0(t):
    """The area under exp(-t u^2) from 0 to 1."""
    return 1 - t / 3 if t < 1e-9 else math.sqrt(math.pi / t) * math.erf(math.sqrt(t)) / 2


def product(f, g):
    """The nine bells of a product of two functions: exponent, factor, place."""
    out = []
    for a, x in f[1]:
        for b, y in g[1]:
            p = a + b
            size = x * y * (4 * a * b / math.pi**2) ** 0.75 * math.exp(-a * b / p * (f[0] - g[0]) ** 2)
            out.append((p, size, (a * f[0] + b * g[0]) / p))
    return out


def motion(f, g):
    total = 0.0
    for a, x in f[1]:
        for b, y in g[1]:
            m, d2 = a * b / (a + b), (f[0] - g[0]) ** 2
            total += x * y * (4 * a * b / math.pi**2) ** 0.75 * (math.pi / (a + b)) ** 1.5 * math.exp(-m * d2) * m * (3 - 2 * m * d2)
    return total


def push(one, two):
    total = 0.0
    for p, k, x in one:
        for q, m, y in two:
            total += 2 * math.pi**2.5 / (p * q * math.sqrt(p + q)) * k * m * f0(p * q / (p + q) * (x - y) ** 2)
    return total


def card(molecule, distance):
    charges, zetas, _ = MOLECULES[molecule]
    f = [(place, [(g * z * z, c) for g, c in BELLS]) for place, z in zip((0.0, distance), zetas)]
    pair = {(a, b): product(f[a], f[b]) for a in (0, 1) for b in (0, 1)}

    def h(a, b):
        pull = sum(-z * 2 * math.pi / p * k * f0(p * (x - r) ** 2) for z, r in zip(charges, (0.0, distance)) for p, k, x in pair[a, b])
        return motion(f[a], f[b]) + pull

    overlap = sum(k * (math.pi / p) ** 1.5 for p, k, _ in pair[0, 1])
    values = [overlap, motion(f[0], f[0]), motion(f[0], f[1]), motion(f[1], f[1]), h(0, 0), h(0, 1), h(1, 1)]
    for a, b, c, d in ((0, 0, 0, 0), (1, 1, 1, 1), (0, 0, 1, 1), (0, 1, 0, 1), (0, 0, 0, 1), (1, 1, 0, 1)):
        values.append(push(pair[a, b], pair[c, d]))
    return dict(zip(NAMES, values))


def walk(v, start, rounds=ROUNDS):
    """Round after round: the density at the start of the round, the energy of the electrons, the level and the ratio c1/c2."""
    s, (x, y) = v["S"], STARTS[start]
    n = x * x + y * y + 2 * x * y * s or 1
    p11, p12, p22 = 2 * x * x / n, 2 * x * y / n, 2 * y * y / n
    out = []
    for number in range(1, rounds + 1):
        both = v["11|22"] - v["12|12"] / 2
        f11 = v["H11"] + p11 * v["11|11"] / 2 + p12 * v["11|12"] + p22 * both
        f22 = v["H22"] + p22 * v["22|22"] / 2 + p12 * v["22|12"] + p11 * both
        f12 = v["H12"] + p11 * v["11|12"] / 2 + p22 * v["22|12"] / 2 + p12 * (3 * v["12|12"] - v["11|22"]) / 2
        energy = (p11 * (v["H11"] + f11) + 2 * p12 * (v["H12"] + f12) + p22 * (v["H22"] + f22)) / 2
        a, b, c = 1 - s * s, f11 + f22 - 2 * s * f12, f11 * f22 - f12 * f12
        level = (b - math.sqrt(b * b - 4 * a * c)) / (2 * a)
        k = -(f12 - level * s) / (f11 - level)
        out.append((number, p11, p12, p22, p11 + p12 * s, energy, level, k))
        c2 = 1 / math.sqrt(k * k + 2 * k * s + 1)
        p11, p12, p22 = 2 * k * k * c2 * c2, 2 * k * c2 * c2, 2 * c2 * c2
    return out


def tables():
    cards = [(m, r, name, f"{value:.6f}") for m, (_, _, distances) in MOLECULES.items() for r in distances for name, value in card(m, r).items()]
    full = card("HeH+", 1.4632)
    rounded = {k: round(x, 4) for k, x in full.items()}
    rounds = []
    for figures, v, starts in (("all", full, STARTS), ("four", rounded, ("no push",))):
        for start in starts:
            for n, *values in walk(v, start):
                rounds.append((figures, start, n, *(f"{x:.6f}" for x in values)))
    return cards, rounds


HEADS = {"cards.csv": ("molecule", "distance_bohr", "integral", "value_hartree"),
         "rounds.csv": ("figures_of_the_card", "start", "round", "P11", "P12", "P22", "electrons_at_helium", "electronic_energy_hartree", "level_hartree", "ratio_c1_c2")}


def make():
    os.makedirs(os.path.join(HERE, "extract"), exist_ok=True)
    for name, body in zip(HEADS, tables()):
        with open(os.path.join(HERE, "extract", name), "w", newline="", encoding="utf-8") as f:
            csv.writer(f, lineterminator="\n").writerows([HEADS[name], *body])


def check():
    faults = 0
    for name, body in zip(HEADS, tables()):
        with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
            rows = list(csv.reader(f))[1:]
        if len(rows) != len(body):
            print(f"fault: {name} has {len(rows)} rows and not {len(body)}")
            faults += 1
        for old, new in zip(rows, body):
            for x, y in zip(old, new):
                if x != str(y) and abs(float(x) - float(y)) > 2e-6:
                    print(f"fault in {name}: {old}")
                    faults += 1
                    break
    v, h = card("HeH+", 1.4632), card("H2", 1.4)
    printed = {"S": 0.4508, "H11": -2.6527, "H12": -1.3472, "H22": -1.7318, "11|11": 1.3072, "22|22": 0.7746, "11|22": 0.6057, "12|12": 0.1773, "11|12": 0.4373, "22|12": 0.3118}
    faults += sum(abs(v[k] - x) > 5.1e-5 for k, x in printed.items())
    printed = {"S": 0.6593, "H11": -1.1204, "H12": -0.9584, "11|11": 0.7746, "11|22": 0.5697, "12|12": 0.2970, "11|12": 0.4441}
    faults += sum(abs(h[k] - x) > 5.1e-5 for k, x in printed.items())
    end = walk(v, "no push", 30)[-1]
    faults += abs(end[5] + 2 / 1.4632 + 2.8607) > 5.1e-5 or abs(end[4] - 1.530) > 5e-4
    print("faults:", faults)
    return faults


def main(args):
    if args not in (["--make"], ["--check"]):
        print(__doc__)
        return 2
    if args == ["--make"]:
        make()
    return 1 if check() else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
