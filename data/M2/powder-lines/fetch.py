#!/usr/bin/env python3
"""Measured lines of twelve powders (NBS Circular 539, 1953 and 1955): check the typed numbers, and compute patterns.

usage:
  python3 -I fetch.py DIR       download the three volumes to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The figures of M2 Chapter 5 import this file for the lines, the edges and the computed patterns.
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/"
FILES = ("nbscircular539v1.pdf", "nbscircular539v2.pdf", "nbscircular539v4.pdf")
RAY = 1.5405                    # angstrom, the wavelength that the circular used for copper rays

# the places of the atoms in one cell, as shares of the edge, for the solids whose pattern is computed
F = [(0, 0, 0), (0, 0.5, 0.5), (0.5, 0, 0.5), (0.5, 0.5, 0)]
BODY = [(0, 0, 0), (0.5, 0.5, 0.5)]


def _shift(points, by):
    return [tuple((a + b) % 1 for a, b in zip(p, by)) for p in points]


ATOMS = {
    "NaCl": [("Na1+", F), ("Cl1-", _shift(F, (0.5, 0.5, 0.5)))],
    "KCl": [("K1+", F), ("Cl1-", _shift(F, (0.5, 0.5, 0.5)))],
    "KBr": [("K1+", F), ("Br1-", _shift(F, (0.5, 0.5, 0.5)))],
    "CaF2": [("Ca2+", F), ("F1-", _shift(F, (0.25, 0.25, 0.25)) + _shift(F, (0.75, 0.75, 0.75)))],
    "Cu": [("Cu", F)],
    "Fe": [("Fe", BODY)],
    "Si": [("Si", F + _shift(F, (0.25, 0.25, 0.25)))],
    "CsCl": [("Cs1+", [(0, 0, 0)]), ("Cl1-", [(0.5, 0.5, 0.5)])],
    "CsI": [("Cs1+", [(0, 0, 0)]), ("I1-", [(0.5, 0.5, 0.5)])],
}

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lines(solid):
    """The measured lines of a solid: (h, k, l), distance in angstrom, strength (the strongest is 100)."""
    return [((int(r["h"]), int(r["k"]), int(r["l"])), float(r["d_angstrom"]), float(r["intensity"]))
            for r in table("extract", "lines") if r["solid"] == solid]


def cell(solid):
    """The edge of a cubic cell in angstrom, as the circular gives it."""
    return next(float(r["edge_angstrom"]) for r in table("extract", "cells") if r["solid"] == solid)


def two_theta(d, ray=RAY):
    return 2 * math.degrees(math.asin(ray / (2 * d)))


def scatter(ion, s):
    """How strongly an ion scatters, in electrons; s is sin(theta)/wavelength in 1/angstrom."""
    r = next(r for r in table("extract", "scattering") if r["ion"] == ion)
    return float(r["c"]) + sum(float(r[f"a{i}"]) * math.exp(-float(r[f"b{i}"]) * s * s) for i in range(1, 6))


def factor(solid, hkl, electrons=False, edge=None):
    """The structure factor of a cell with a centre, or its size for silicon. electrons=True counts f as the number of electrons."""
    n = sum(i * i for i in hkl)
    s = math.sqrt(n) / (2 * (edge or cell(solid)))
    count = {r["ion"]: float(r["electrons"]) for r in table("extract", "scattering")}
    c = d = 0.0
    for ion, places in ATOMS[solid]:
        f = count[ion] if electrons else scatter(ion, s)
        for p in places:
            w = 2 * math.pi * sum(i * x for i, x in zip(hkl, p))
            c, d = c + f * math.cos(w), d + f * math.sin(w)
    return c if abs(d) < 1e-6 * max(1.0, abs(c)) else math.hypot(c, d)


def copies(hkl):
    """The number of planes of one kind in a cube: the orders of the three numbers, times their signs."""
    h, k, l = hkl
    return len({(a, b, c) for a, b, c in ((h, k, l), (h, l, k), (k, h, l), (k, l, h), (l, h, k), (l, k, h))}) * 2 ** sum(i != 0 for i in hkl)


def pattern(solid, top=90.0, electrons=False):
    """The computed lines up to the angle 2 theta = top: ((h, k, l), angle, strength), the strongest is 100.

    Strength = copies x F squared x the factor (1 + cos^2 2t) / (sin^2 t cos t) of a powder. The ions stand still in this
    sum, so it gives too much at high angles. Planes that share one angle are added up."""
    a, out = cell(solid), {}
    for h in range(0, 12):
        for k in range(0, h + 1):
            for l in range(0, k + 1):
                n = h * h + k * k + l * l
                if n == 0 or RAY * math.sqrt(n) / (2 * a) >= 1:
                    continue
                t = math.asin(RAY * math.sqrt(n) / (2 * a))
                if 2 * math.degrees(t) > top:
                    continue
                size = copies((h, k, l)) * factor(solid, (h, k, l), electrons) ** 2
                size *= (1 + math.cos(2 * t) ** 2) / (math.sin(t) ** 2 * math.cos(t))
                out[n] = ((h, k, l), out.get(n, (None, 0.0))[1] + size)      # 511 and 333 share a line: the name of 511 stays
    big = max(v for _, v in out.values())
    return [(name, two_theta(a / math.sqrt(n)), 100 * v / big) for n, (name, v) in sorted(out.items()) if v / big > 1e-9]


def check():
    for name in ("lines", "cells"):
        if table("extract", name) != table("typed-again", name):
            fault(f"{name}: the two typings are not the same")
    allowed = {"F": lambda h, k, l: h % 2 == k % 2 == l % 2, "I": lambda h, k, l: (h + k + l) % 2 == 0, "P": lambda h, k, l: True}
    for r in table("extract", "cells"):
        a, worst = float(r["edge_angstrom"]), 0.0
        for hkl, d, _ in lines(r["solid"]):
            if not allowed[r["lattice"]](*hkl):
                fault(f"{r['solid']}: the lattice {r['lattice']} has no line {hkl}")
            off = d * math.sqrt(sum(i * i for i in hkl)) / a - 1
            worst = max(worst, abs(off))
            if abs(off) > 0.0012:
                fault(f"{r['solid']} {hkl}: the distance {d} gives {a * (1 + off):.4f} and not {a}")
        print(f"{r['solid']}: {len(lines(r['solid']))} lines, the worst edge is {100 * worst:.3f} percent off")
    for r in table("extract", "scattering"):
        if abs(scatter(r["ion"], 0.0) - float(r["electrons"])) > 0.05:
            fault(f"{r['ion']}: {scatter(r['ion'], 0.0):.3f} at the angle zero and not {r['electrons']}")
    # rutile is tetragonal: a from (200), c from (002), and the other nine lines must follow
    d = {hkl: v for hkl, v, _ in lines("TiO2")}
    a, c = 2 * d[(2, 0, 0)], 2 * d[(0, 0, 2)]
    for (h, k, l), v in d.items():
        w = 1 / math.sqrt((h * h + k * k) / a ** 2 + l * l / c ** 2)
        if abs(w / v - 1) > 0.002:
            fault(f"TiO2 {(h, k, l)}: {v} and not {w:.4f}")
    print(f"TiO2: a = {a:.3f}, c = {c:.3f}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name in FILES:
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(BASE + name, headers={"User-Agent": "chemistry3-handbook-fetch"})
            with urllib.request.urlopen(request, timeout=120) as r, open(path, "wb") as f:
                f.write(r.read())
            time.sleep(5)
        with open(path, "rb") as f:
            if hashlib.sha256(f.read()).hexdigest() != want[name]:
                fault(f"{name} is not the file of 2026-12-28; compare the numbers by eye")


def main(args):
    if len(args) != 1:
        print(__doc__)
        return 2
    if args[0] != "--check":
        fetch(args[0])
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
