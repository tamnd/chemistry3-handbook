#!/usr/bin/env python3
"""Lines of alumina and of five solids beside it, and the X-ray lines of sixteen elements: check the typed numbers.

usage:
  python3 -I fetch.py DIR       download the sources to DIR and compare their checksums, then check the numbers
  python3 -I fetch.py --check   check the numbers only, without the network

The figures of M3 Chapter 3 import this file for the lines, the cells and the angles.
"""

import csv
import hashlib
import math
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NBS = "https://nvlpubs.nist.gov/nistpubs/Legacy/circ/"
FILES = {f"nbscircular539v{n}.pdf": NBS + f"nbscircular539v{n}.pdf" for n in (2, 3, 5, 6, 9)}
FILES["Table_1-2.pdf"] = "https://xdb.lbl.gov/Section1/Table_1-2.pdf"
RAY = 1.5406                    # angstrom, the copper line of the book; the circular used 1.5405
AVOGADRO = 6.02214076e23

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def lines(solid):
    """The measured lines of a solid: (h, k, l), distance in angstrom, strength (the strongest is 100, 0 is "under 1")."""
    return [((int(r["h"]), int(r["k"]), int(r["l"])), float(r["d_angstrom"]), float(r["strength"]))
            for r in table("extract", "lines") if r["solid"] == solid]


def cell(solid):
    """The edges a, b and c in angstrom and the angle between a and b."""
    r = next(r for r in table("extract", "cells") if r["solid"] == solid)
    return tuple(float(r[k]) for k in ("a_angstrom", "b_angstrom", "c_angstrom", "angle_deg"))


def distance(hkl, a, b, c, angle):
    """The distance of the planes hkl, for the angles 90 and 120 degrees between a and b."""
    h, k, l = hkl
    if angle == 120:
        return 1 / math.sqrt(4 * (h * h + h * k + k * k) / (3 * a * a) + l * l / (c * c))
    return 1 / math.sqrt((h / a) ** 2 + (k / b) ** 2 + (l / c) ** 2)


def two_theta(d, ray=RAY):
    return 2 * math.degrees(math.asin(ray / (2 * d)))


def energies():
    """The K alpha 1 energy in electronvolts: symbol -> (number of the element, energy)."""
    return {r["element"]: (int(r["number"]), float(r["k_alpha_ev"])) for r in table("extract", "x-ray-lines")}


def check():
    if table("extract", "lines") != table("typed-again", "lines"):
        fault("lines: the two typings are not the same")
    for r in table("extract", "cells"):
        edges, worst = cell(r["solid"]), 0.0
        for hkl, d, _ in lines(r["solid"]):
            off = distance(hkl, *edges) / d - 1
            worst = max(worst, abs(off))
            if abs(off) > 0.0025:
                fault(f"{r['solid']} {hkl}: {d} and not {distance(hkl, *edges):.4f}")
        a, b, c, angle = edges
        size = a * b * c * math.sin(math.radians(angle)) * 1e-24
        density = float(r["formulas"]) * float(r["molar_mass"]) / AVOGADRO / size
        print(f"{r['solid']}: {len(lines(r['solid']))} lines, the worst is {100 * worst:.2f} percent off, density {density:.3f}")
    # brucite has no cell in the table: a from (110), c from (001), and the other lines must follow
    d = {hkl: v for hkl, v, _ in lines("Mg(OH)2")}
    a, c = 2 * d[(1, 1, 0)], d[(0, 0, 1)]
    for hkl, v in d.items():
        if abs(distance(hkl, a, a, c, 120) / v - 1) > 0.0025:
            fault(f"Mg(OH)2 {hkl}: {v} and not {distance(hkl, a, a, c, 120):.4f}")
    print(f"Mg(OH)2: a = {a:.3f}, c = {c:.3f}")
    # the rule of Moseley, 10.2 eV times (Z - 1) squared, must be near each energy
    for name, (z, e) in energies().items():
        if abs(10.2 * (z - 1) ** 2 / e - 1) > 0.1:
            fault(f"{name}: the rule gives {10.2 * (z - 1) ** 2:.0f} eV and the table {e}")


def fetch(out):
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(HERE, "SHA256SUMS"), encoding="utf-8") as f:
        want = {name: h for h, name in (row.split() for row in f)}
    for name, address in FILES.items():
        path = os.path.join(out, name)
        if not os.path.exists(path):
            request = urllib.request.Request(address, headers={"User-Agent": "chemistry3-handbook-fetch"})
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
