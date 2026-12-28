#!/usr/bin/env python3
"""Photoacids and a photobase: compare the two typings and go round the cycle of Foerster.

usage:
  python3 -I fetch.py --check

The program loads nothing from the net. The addresses of the four papers are in CITATION.md.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HCN = 6.02214076e23 * 6.62607015e-34 * 299792458.0 * 1e9 / 1000.0  # kJ nm/mol
STEP = 8.314462618 * 298.15 * math.log(10.0) / 1000.0  # kJ/mol for one unit of pKa
EV = 96.48533212  # kJ/mol

# The same numbers, typed by columns; acid constants in tenths, energies in hundredths of an electronvolt,
# rate constants in units of 1e7 per second.
DYES = {
    "acid_absorbs": [329, 324, 400, 453],
    "acid_glows": [360, 397, 418, 515],
    "base_absorbs": [350, 366, 450, 490],
    "base_glows": [425, 453, 510, 515],
}
TENTHS = {"pka": [95, 78, 72, 64], "pka_star": [28, 4, 4, 63]}
BASE = {"absorbs_ev": [420, 367], "glows_ev": [288, 222]}
RATES = [30000, 800, 500, 125, 25, 91000]

faults = []


def fault(text):
    faults.append(text)
    print("fault:", text)


def table(name):
    with open(os.path.join(HERE, "extract", name), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(row for row in f if not row.startswith("#")))


def check():
    dyes = table("four-dyes.csv")
    for i, r in enumerate(dyes):
        for c, col in DYES.items():
            if int(r[c]) != col[i]:
                fault(f"{r['dye']}: {c} differs")
        for c, col in TENTHS.items():
            if round(10 * float(r[c])) != col[i]:
                fault(f"{r['dye']}: {c} differs")
        absorbs = HCN / int(r["acid_absorbs"]) - HCN / int(r["base_absorbs"])
        glows = HCN / int(r["acid_glows"]) - HCN / int(r["base_glows"])
        mean = (absorbs + glows) / 2
        print(f"{r['dye']:18} difference {mean:5.1f} kJ/mol   pKa* {float(r['pka']) - mean / STEP:5.2f}   published {r['pka_star']}")
    base = table("photobase.csv")
    for i, r in enumerate(base):
        for c, col in BASE.items():
            if round(100 * float(r[c])) != col[i]:
                fault(f"photobase: {c} differs in row {i + 1}")
    gap = sum(float(base[0][c]) - float(base[1][c]) for c in BASE) / 2
    print(f"{'quinoline':18} difference {gap * EV:5.1f} kJ/mol   pKa* {4.0 + gap * EV / STEP:5.2f}   published 14.1")
    for r, again in zip(table("time-for-a-proton.csv"), RATES, strict=True):
        if round(float(r["k_per_s"]) / 1e7) != again:
            fault(f"{r['acid']} in {r['liquid']}: the rate constant differs")


def main(args):
    if args != ["--check"]:
        print(__doc__)
        return 2
    check()
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
