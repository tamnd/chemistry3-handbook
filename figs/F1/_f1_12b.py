"""Shared by the figures of F1, Chapter 12, Section 12.2: the bond curve of hydrogen and the parabola at its lowest point.

The curve is that of data/P1/pachucki-2010 (energies of two hydrogen atoms at fixed distances), the same as in P1, Chapter 9. Near the lowest point a
polynomial of degree 6 goes through the table, and between the other points a cubic curve through the four nearest ones.
"""

import csv

import numpy as np

with open("data/P1/pachucki-2010/extract/h2-curve.csv", encoding="utf-8") as fh:
    ROWS = [(float(r["d_pm"]), float(r["E_kJ_per_mol"])) for r in csv.DictReader(fh)]
D, E = (np.array(v) for v in zip(*ROWS))
NEAR = (D > 66) & (D < 84.7)
FIT = np.polynomial.Polynomial.fit(D[NEAR], E[NEAR], 6)
assert np.abs(FIT(D[NEAR]) - E[NEAR]).max() < 0.02          # kJ/mol
SLOPE, BEND = FIT.deriv(), FIT.deriv(2)
FLOOR = next(float(r.real) for r in SLOPE.roots() if abs(r.imag) < 1e-9 and 72 < r.real < 76)      # pm
DEPTH = -float(FIT(FLOOR))                                  # kJ/mol
STIFF = float(BEND(FLOOR))                                  # kJ/mol per pm^2
NEWTON = STIFF * 1e3 / 6.02214076e23 / 1e-24                # N/m
assert (round(FLOOR, 1), round(DEPTH)) == (74.1, 458)


def bond(d):
    """The energy of the pair at the distance d in pm, counted from the lowest point, in kJ/mol."""
    if 66 < d < 84.6:
        return float(FIT(d)) + DEPTH
    i = min(max(int(np.searchsorted(D, d)) - 2, 0), len(D) - 4)
    x, y = D[i:i + 4], E[i:i + 4]
    return sum(float(y[m] * np.prod([(d - x[n]) / (x[m] - x[n]) for n in range(4) if n != m])) for m in range(4)) + DEPTH


def parabola(d):
    """The same for a spring with the stiffness of the curve at its lowest point."""
    return STIFF * (d - FLOOR) ** 2 / 2
