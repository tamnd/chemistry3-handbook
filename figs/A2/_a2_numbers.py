"""The shared numbers of A2: Tables A and H of Section 3.2 of docs/plan/volumes/A2.md, with their sources there, and what follows
from them. A figure takes its number from here, so that a corrected value changes on every page. Correct a number here and in
the plan in the same pull request, and say from which source.
"""

import itertools
import re

# Table A: the mass in u and the share in percent of the atoms (nistisotopes2015)
ISOTOPES = {
    "H": ((1.007825, 99.9885), (2.014102, 0.0115)), "C": ((12.0, 98.93), (13.003355, 1.07)), "N": ((14.003074, 99.636), (15.000109, 0.364)),
    "O": ((15.994915, 99.757), (16.999132, 0.038), (17.999160, 0.205)), "F": ((18.998403, 100.0),),
    "S": ((31.972071, 94.99), (32.971459, 0.75), (33.967867, 4.25)), "Cl": ((34.968853, 75.76), (36.965903, 24.24)),
    "Br": ((78.918338, 50.69), (80.916290, 49.31)), "I": ((126.904472, 100.0),)}
ELECTRON = 0.000549

# Table H: the frequency in MHz at 9.40 T
MHZ = {"proton": 400.2, "carbon": 100.6}


def atoms(formula):
    """The atoms of a plain formula, as {"C": 3, "H": 6, "O": 1} for C3H6O."""
    out = {}
    if "".join(a + n for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula)) != formula:
        raise ValueError(f"{formula} is not a plain formula")
    for a, n in re.findall(r"([A-Z][a-z]?)(\d*)", formula):
        out[a] = out.get(a, 0) + int(n or 1)
    return out


def exact(formula, ion=False):
    """The mass of the formula in u with the lightest isotope of each element. For the elements of the table it is also the one with
    the largest share. ion takes one electron away."""
    return sum(n * ISOTOPES[a][0][0] for a, n in atoms(formula).items()) - (ELECTRON if ion else 0.0)


def unsaturation(formula):
    """Rings and double bonds together: D of F4 Chapter 5, with C and N at their usual number of bonds."""
    n = atoms(formula)
    halogens = sum(n.get(a, 0) for a in ("F", "Cl", "Br", "I"))
    return (2 * n.get("C", 0) + 2 + n.get("N", 0) - n.get("H", 0) - halogens) / 2


def pattern(formula, least=1e-4):
    """The isotope pattern as {whole number: height}, with 100 for the tallest peak: the peaks of one whole number are added."""
    now = {0: 1.0}
    for a, n in atoms(formula).items():
        first = round(ISOTOPES[a][0][0])
        steps = [(round(m) - first, p / 100) for m, p in ISOTOPES[a]]
        for _ in range(n):
            new = {}
            for (k, p), (d, q) in itertools.product(now.items(), steps):
                new[k + d] = new.get(k + d, 0.0) + p * q
            now = {k: p for k, p in new.items() if p > 1e-12}
    low, most = sum(n * round(ISOTOPES[a][0][0]) for a, n in atoms(formula).items()), max(now.values())
    return {low + k: 100 * p / most for k, p in sorted(now.items()) if p / most > least}


__all__ = ["ELECTRON", "ISOTOPES", "MHZ", "atoms", "exact", "pattern", "unsaturation"]
