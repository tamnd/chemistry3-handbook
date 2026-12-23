#!/usr/bin/env python3
"""The absorption of four thiacyanine dyes and of eight polyenes: check the typed numbers.

Both tables are typed, and nothing is downloaded. The program compares the two typings. For the polyenes it computes the last
column of the table again from equation (14) of Kuhn (1949), and for the dyes it prints what a box with flat walls gives.

usage: python3 -I fetch.py
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BOX = 0.376030  # h^2/(8 m_e), in eV nm^2
LIGHT = 1239.842  # h c, in eV nm


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    faults = 0
    for name, rows in (("thiacyanines", 4), ("polyenes", 8)):
        typed = table("extract", name)
        if typed != table("typed-again", name) or len(typed) != rows:
            print(f"fault: {name}: the two typings differ, or there are not {rows} rows")
            faults += 1
    for r in table("extract", "polyenes"):
        j, printed = int(r["double_bonds"]), float(r["kuhn_computed_angstrom"])
        again = 1.23e4 / (18.8 / (2 * j + 1) + 2.00 * (1 - 1 / (2 * j)))
        if abs(again / printed - 1) > 0.01:
            print(f"fault: {r['polyene']}: printed {printed:.0f}, the formula gives {again:.0f}")
            faults += 1
    for r in table("extract", "thiacyanines"):
        n = int(r["electrons"])
        box = LIGHT * (n * 0.139) ** 2 / (BOX * (n + 1))
        print(f"{r['dye']}: measured {r['wavelength_nm']} nm, a box of {n} bonds of 139 pm gives {box:.0f} nm")
    print("two tables, 12 rows,", "no fault" if not faults else f"{faults} faults")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
