#!/usr/bin/env python3
"""Gibbs energies of hydration of twelve small molecules, measured and from a full box of moving water. For Chapter 8 of volume Q2.

usage:
  python fetch.py --check         check the table and the numbers that the chapter prints. No network
  python fetch.py --take FILE     make extract/measured.csv again from a copy of the source, the file database.txt of FreeSolv 0.52:
                                  https://raw.githubusercontent.com/MobleyLab/FreeSolv/master/database.txt (28 December 2026)

The rule of the choice: the ten molecules of the table in the chapter, at least three of each kind (no partner, one side only, both sides),
and one more of the first and of the last kind for the lab.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "extract", "measured.csv")
KCAL = 4.184
# name, name in the source, formula, kind, measured and computed with a force field in a box of moving water, both in kcal/mol
MOLECULES = [
    ("methane", "methane", "CH4", "no partner", 2.00, 2.45),
    ("ethane", "ethane", "C2H6", "no partner", 1.83, 2.46),
    ("butane", "n-butane", "C4H10", "no partner", 2.10, 2.59),
    ("benzene", "benzene", "C6H6", "no partner", -0.90, -0.81),
    ("toluene", "toluene", "C7H8", "no partner", -0.90, -0.79),
    ("dimethyl ether", "methoxymethane", "C2H6O", "one side only", -1.91, -0.85),
    ("ethanal", "acetaldehyde", "C2H4O", "one side only", -3.50, -3.37),
    ("acetone", "acetone", "C3H6O", "one side only", -3.80, -3.51),
    ("methanol", "methanol", "CH4O", "both sides", -5.10, -3.49),
    ("ethanol", "ethanol", "C2H6O", "both sides", -5.00, -3.39),
    ("acetic acid", "acetic acid", "C2H4O2", "both sides", -6.69, -7.28),
    ("acetamide", "acetamide", "C2H5NO", "both sides", -9.71, -8.82),
]
KEPT_BACK = ("ethane", "acetic acid")
# What the chapter prints, in kJ/mol: mean error and mean size of the error for the ten, and for each kind
PRINTED = {"all": ("2.8", "2.8"), "no partner": ("1.2", "1.2"), "one side only": ("2.1", "2.1"), "both sides": ("5.7", "5.7")}


def take(path):
    found = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        cell = [c.strip() for c in line.split(";")]
        if line[0] != "#" and len(cell) > 5:
            found[cell[2]] = cell
    with open(TABLE, "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(["molecule", "formula", "kind", "measured_kJ_per_mol", "moving_water_kJ_per_mol"])
        for name, source, formula, kind, m, b in MOLECULES:
            cell = found[source]
            assert (float(cell[3]), float(cell[5])) == (m, b), name
            w.writerow([name, formula, kind, "%.2f" % (float(cell[3]) * KCAL), "%.2f" % (float(cell[5]) * KCAL)])


def check():
    with open(TABLE, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    assert [(r["molecule"], r["formula"], r["kind"]) for r in rows] == [(n, f, k) for n, _, f, k, _, _ in MOLECULES]
    error = {}
    for r, (name, _, _, kind, m, b) in zip(rows, MOLECULES):
        assert r["measured_kJ_per_mol"] == "%.2f" % (m * KCAL) and r["moving_water_kJ_per_mol"] == "%.2f" % (b * KCAL), name
        error[name] = (kind, (b - m) * KCAL)
    for kind, text in PRINTED.items():
        d = [e for n, (k, e) in error.items() if n not in KEPT_BACK and kind in ("all", k)]
        now = ("%.1f" % (sum(d) / len(d)), "%.1f" % (sum(map(abs, d)) / len(d)))
        assert now == text, (kind, now)
        print("%-14s %2d molecules, mean error %s, mean size of the error %s kJ/mol" % (kind, len(d), *now))
    for name in KEPT_BACK:
        print("%-14s kept back for the lab, error %.1f kJ/mol" % (name, error[name][1]))


if __name__ == "__main__":
    if "--take" in sys.argv:
        take(sys.argv[sys.argv.index("--take") + 1])
    check()
