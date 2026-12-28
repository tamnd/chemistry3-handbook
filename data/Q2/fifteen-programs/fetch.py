#!/usr/bin/env python3
"""How far fifteen programs are apart for the energy curves of 71 crystals. For Chapter 13 of volume Q2.

usage:
  python fetch.py --check         check the tables and the numbers that the chapter prints. No network
  python fetch.py --take FILE     make all tables of extract/ again from a copy of the source, the file history.tar.gz of DeltaCodesDFT:
                                  https://github.com/molmod/DeltaCodesDFT (28 December 2026, state of 28 April 2020)

The rule of the choice: every entry of every program is counted. "The first entry" is the one at the top of a program's file, which
is the newest one there. curves.csv has the six crystals that the chapter names: magnesium, aluminium, silicon, copper, silver, gold.
"""

import csv
import math
import os
import statistics
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
FILES = {
    "ABINIT": "abinit-history", "BigDFT": "BigDFT-history", "CASTEP": "CASTEP-history", "DACAPO": "DACAPO-history", "Elk": "Elk-history",
    "exciting": "Exciting-history", "FHI-aims": "AIMS-history", "FLEUR": "FLEUR", "FPLO": "FPLO-history", "GPAW": "GPAW-history",
    "OpenMX": "OpenMX-history", "Quantum ESPRESSO": "QE-history", "RSPt": "RSPt-history", "VASP": "VASP-history", "WIEN2k": "WIEN2k-history",
}
SIX = ["Mg", "Al", "Si", "Cu", "Ag", "Au"]
UNIT = 1e9 / 1.602176634e-19 / 1e30  # one GPa in eV for each cubic angstrom


def energy(curve, volume):
    """The curve of Birch and Murnaghan in eV for each atom, zero at its lowest place."""
    v0, b0, b1 = curve
    x = (v0 / volume) ** (2 / 3)
    return 9 * v0 * b0 * UNIT / 16 * ((x - 1) ** 3 * b1 + (x - 1) ** 2 * (6 - 4 * x))


def apart(a, b, centre=None, n=60):
    """The root of the mean square of the gap between two curves, in meV for each atom, from 6 percent below to 6 percent above the centre."""
    centre = centre or (a[0] + b[0]) / 2
    total = 0
    for i in range(n + 1):
        volume = centre * (0.94 + 0.12 * i / n)
        weight = 1 if i in (0, n) else 4 if i % 2 else 2
        total += weight * (energy(a, volume) - energy(b, volume)) ** 2
    return 1000 * math.sqrt(total / 3 / n)


def together(a, b):
    """The mean gap of two entries over the crystals that both have, the median, the largest one, and the number of crystals."""
    gaps = [apart(a[e], b[e]) for e in a if e in b]
    return statistics.mean(gaps), statistics.median(gaps), max(gaps), len(gaps)


def entries(text):
    """All entries of one file: a line with # and a sentence, then one line for each crystal."""
    out = []
    for line in text.splitlines():
        cell = line.split()
        if line.startswith("#"):
            if not out or out[-1][1]:
                out.append(["", {}])
            out[-1][0] = (out[-1][0] + " " + line[1:].strip()).strip()
        elif len(cell) >= 4:
            try:
                out[-1][1][cell[0]] = tuple(float(c) for c in cell[1:4])
            except ValueError:
                pass  # a crystal that this entry does not have
    return out


def write(name, head, rows):
    with open(os.path.join(HERE, "extract", name), "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(head)
        w.writerows(rows)


def read(name):
    with open(os.path.join(HERE, "extract", name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def take(path):
    found = {}
    with tarfile.open(path) as tar:
        for member in tar.getmembers():
            if member.isfile() and member.name.endswith(".txt"):
                found[os.path.basename(member.name)[:-4]] = entries(tar.extractfile(member).read().decode("utf-8", "replace"))
    all_of = {p: found[f] for p, f in FILES.items()}
    first = {p: e[0][1] for p, e in all_of.items()}
    judge, measured = first["WIEN2k"], found["exp"][0][1]
    # A test of our own formula against numbers printed in the paper of 2014 (its Tables VIII and IX): the centre is there the volume of WIEN2k
    vasp, gpaw, old = all_of["VASP"][-1][1], all_of["GPAW"][-1][1], all_of["WIEN2k"][1][1]
    ours = [statistics.mean(apart(c[e], old[e], old[e][0]) for e in c if e in old) for c in (vasp, gpaw)]
    print("paper of 2014: 1.9 and 3.3 meV for each atom, here %.2f and %.2f" % tuple(ours))
    assert ["%.1f" % x for x in ours] == ["1.9", "3.3"]
    rows = []
    for p, list_ in all_of.items():
        for i, (label, curves) in enumerate(list_, 1):
            m = together(curves, judge)
            rows.append([p, i, label.split(" -- ")[0].split(" - calc")[0].strip(), len(curves)] + ["%.2f" % x for x in m[:3]])
    write("entries.csv", ["program", "place_in_file", "label", "crystals", "mean_meV", "median_meV", "largest_meV"], rows)
    write("pairs.csv", ["program_a", "program_b", "crystals", "mean_meV"],
          [[a, b, together(first[a], first[b])[3], "%.2f" % together(first[a], first[b])[0]] for i, a in enumerate(FILES) for b in list(FILES)[i + 1:]])
    write("measured.csv", ["program", "crystals", "mean_meV", "median_meV"],
          [[p, together(first[p], measured)[3], "%.2f" % together(first[p], measured)[0], "%.2f" % together(first[p], measured)[1]] for p in FILES])
    write("curves.csv", ["program", "crystal", "volume_A3", "stiffness_GPa", "bend"],
          [[p, e, "%.3f" % c[e][0], "%.2f" % c[e][1], "%.3f" % c[e][2]] for p, c in list(first.items()) + [("measured", measured)] for e in SIX])


def check():
    pairs = {(r["program_a"], r["program_b"]): float(r["mean_meV"]) for r in read("pairs.csv")}
    assert len(pairs) == 105 and len(read("measured.csv")) == 15 and len(read("curves.csv")) == 96
    curves = {(r["program"], r["crystal"]): (float(r["volume_A3"]), float(r["stiffness_GPa"]), float(r["bend"])) for r in read("curves.csv")}
    values = list(pairs.values())
    assert "%.1f" % statistics.median(values) == "1.2" and sum(v < 1 for v in values) == 41 and sum(v < 2 for v in values) == 83
    without = [v for k, v in pairs.items() if "DACAPO" not in k]
    assert (len(without), "%.1f" % min(without), "%.1f" % max(without)) == (91, "0.2", "2.4")
    old = [v for k, v in pairs.items() if "DACAPO" in k]
    assert ("%.1f" % min(old), "%.1f" % max(old)) == ("5.9", "6.5"), (min(old), max(old))
    far = [float(r["mean_meV"]) for r in read("measured.csv") if r["program"] != "DACAPO"]
    assert ("%.1f" % min(far), "%.1f" % max(far)) == ("22.1", "23.5"), (min(far), max(far))
    printed = {"Mg": ("22.86", "23.10", "22.65"), "Al": ("16.36", "16.54", "16.27"), "Si": ("20.40", "20.54", "19.82"),
               "Cu": ("11.94", "12.31", "11.65"), "Ag": ("17.74", "17.98", "16.85"), "Au": ("17.88", "18.23", "16.82")}
    for e in SIX:
        size = [c[0] for (p, k), c in curves.items() if k == e and p != "measured"]
        now = tuple("%.2f" % x for x in (min(size), max(size), curves["measured", e][0]))
        assert now == printed[e], (e, now)
        print("%s  volume for each atom by 15 programs %s to %s, measured %s cubic angstrom" % ((e,) + now))
    silver = statistics.median(apart(curves[p, "Ag"], curves["measured", "Ag"]) for p in FILES)
    assert "%.0f" % silver == "21"
    recipes = {}
    for r in read("entries.csv"):
        recipes.setdefault(r["program"], []).append(float(r["mean_meV"]))
    assert (min(recipes["CASTEP"]), max(recipes["CASTEP"])) == (0.47, 6.45) and (min(recipes["ABINIT"]), max(recipes["ABINIT"])) == (0.56, 14.49)
    assert len(read("entries.csv")) == 57 and [len(recipes[p]) for p in ("CASTEP", "ABINIT")] == [8, 13]
    print("%d pairs of programs, median %.1f meV for each atom" % (len(pairs), statistics.median(values)))

if __name__ == "__main__":
    if "--take" in sys.argv:
        take(sys.argv[sys.argv.index("--take") + 1])
    check()
