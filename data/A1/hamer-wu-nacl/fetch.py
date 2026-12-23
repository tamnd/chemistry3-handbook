#!/usr/bin/env python3
"""The mean activity coefficients of three substances at 25 °C (Hamer and Wu 1972, Tables 4, 16 and 34): check the typed numbers.

The paper is a picture without text, so the numbers are typed and nothing is downloaded. The paper fits each column with an
equation and prints its constants. This program computes each value from the equation again and compares it with the typed one.

usage: python3 -I fetch.py
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
A = 0.5108  # the constant of the paper for 25 °C, in (kg/mol)^(1/2)
FITS = {
    "nacl": (30, 1.4495, (2.0442e-2, 5.7927e-3, -2.8860e-4)),
    "hcl": (39, 1.525, (1.0494e-1, 6.5360e-3, -4.2058e-4, -4.0700e-6, 5.2580e-7)),
    "kno3": (24, 0.975, (-1.0090e-1, 6.8017e-3)),
}


def fit(m, b, more):
    root = math.sqrt(m)
    return 10 ** (-A * root / (1 + b * root) + sum(k * m ** (i + 1) for i, k in enumerate(more)))


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return [(r["molality_mol_per_kg"], r["gamma"]) for r in csv.DictReader(f)]


def main():
    faults = 0
    for name, (rows, b, more) in FITS.items():
        typed, again = table("extract", name), table("typed-again", name)
        if typed != again or len(typed) != rows:
            print(f"fault: {name}: the two typings differ, or there are not {rows} rows")
            faults += 1
        worst = 0.0
        for m, g in typed:
            one = 10 ** -len(g.split(".")[1])  # one unit of the last digit
            off = abs(float(g) - fit(float(m), b, more)) / one
            worst = max(worst, off)
            if off > 0.6:
                print(f"fault: {name}, {m} mol/kg: typed {g}, the equation gives {fit(float(m), b, more):.4f}")
                faults += 1
        print(f"{name}: {len(typed)} values, at most {worst:.2f} units of the last digit from the equation of the paper")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
