#!/usr/bin/env python3
"""Invented analyses of crystals for E4, Chapter 3. No stone stands behind them.

usage:
  python3 -I fetch.py          compute the files again and compare them with extract/
  python3 -I fetch.py --write  write extract/
  python3 -I fetch.py --check  the same as without an option, without the network

Each analysis begins with a formula. The program turns it into percent, puts a small scatter with a fixed seed on each number and rounds
to 0.1 percent. Sample C is a mixture of two crystals on purpose, as when the beam of an instrument hits the line between two grains.
"""

import csv
import io
import os
import random
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ATOM = {"O": 15.999, "Na": 22.990, "Mg": 24.305, "Al": 26.982, "Si": 28.085, "K": 39.098, "Ca": 40.078, "Fe": 55.845}
OXIDE = {"SiO2": ("Si", 1, 2), "Al2O3": ("Al", 2, 3), "FeO": ("Fe", 1, 1), "MgO": ("Mg", 1, 1), "CaO": ("Ca", 1, 1), "Na2O": ("Na", 2, 1), "K2O": ("K", 2, 1)}
A = {"Si": 1, "Mg": 1.64, "Fe": 0.36}
B = {"Si": 2.45, "Al": 1.55, "Ca": 0.55, "Na": 0.43, "K": 0.02}
OLIVINE, PYROXENE = {"Si": 1, "Mg": 1.8, "Fe": 0.2}, {"Si": 2, "Mg": 1.8, "Fe": 0.2}
RINGS = ((60, 72), (150, 69), (240, 64), (290, 74), (360, 66), (450, 45))       # distance from the middle in micrometres, percent of anorthite
faults = []


def mass(oxide):
    e, a, b = OXIDE[oxide]
    return a * ATOM[e] + b * ATOM["O"]


def percent(formula):
    w = {o: formula[OXIDE[o][0]] / OXIDE[o][1] * mass(o) for o in OXIDE if OXIDE[o][0] in formula}
    return {o: 100 * v / sum(w.values()) for o, v in w.items()}


def seats(analysis, oxygen):
    """The number of atoms of each metal for so many atoms of oxygen."""
    f = oxygen / sum(w / mass(o) * OXIDE[o][2] for o, w in analysis.items())
    return {OXIDE[o][0]: w / mass(o) * OXIDE[o][1] * f for o, w in analysis.items()}


def tables():
    dice = random.Random(33)
    two = {o: 0.75 * v + 0.25 * percent(PYROXENE)[o] for o, v in percent(OLIVINE).items()}
    three = [["sample", "oxide", "percent"]]
    for name, clean in (("A", percent(A)), ("B", percent(B)), ("C", two)):
        three += [[name, o, f"{v * (1 + dice.gauss(0, 0.003)):.1f}"] for o, v in clean.items()]
    rings = [["from_middle_um", "CaO_percent", "Na2O_percent"]]
    for x, an in RINGS:
        p = percent({"Si": 3 - an / 100, "Al": 1 + an / 100, "Ca": an / 100, "Na": 1 - an / 100})
        rings.append([x, f"{p['CaO']:.1f}", f"{p['Na2O']:.1f}"])
    return {"three-crystals.csv": three, "zoned-feldspar.csv": rings}


def main():
    for name, table in tables().items():
        out = io.StringIO()
        csv.writer(out, lineterminator="\n").writerows(table)
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(out.getvalue())
        elif open(path, encoding="utf-8").read() != out.getvalue():
            faults.append(f"extract/{name} is not what the program makes")
    analysis = {}
    for s, o, v in tables()["three-crystals.csv"][1:]:
        analysis.setdefault(s, {})[o] = float(v)
    for s, oxygen, full in (("A", 4, 3), ("B", 8, 5), ("C", 4, 3)):
        n = seats(analysis[s], oxygen)
        print(f"  {s}: total {sum(analysis[s].values()):.1f} percent, seats {sum(n.values()):.3f} of {full}, ", {k: round(v, 3) for k, v in n.items()})
        if (abs(sum(n.values()) - full) > 0.015) != (s == "C"):
            faults.append(f"{s}: the sum of the seats does not say what the lab says")
    for x, ca, na in tables()["zoned-feldspar.csv"][1:]:
        a, b = float(ca) / mass("CaO"), 2 * float(na) / mass("Na2O")
        print(f"  {x} um: {100 * a / (a + b):.0f} percent of anorthite")
    for f in faults:
        print("fault:", f)
    print(f"{len(faults)} faults")
    sys.exit(bool(faults))


if __name__ == "__main__":
    main()
