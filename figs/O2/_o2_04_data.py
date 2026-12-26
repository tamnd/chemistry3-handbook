"""The calculated numbers of data/O2/calculated-gri for the figures of Chapter 4 of O2.

    change(("water", "acetone"), ("...",))      # kJ/mol, products minus reactants
    charges("bromomethane"), places("bromomethane")
"""

import csv
import os

HARTREE = 2625.4996           # kJ/mol
FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data/O2/calculated-gri/extract")


def _table(name):
    with open(os.path.join(FOLDER, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def change(left, right):
    """The energy of the products minus the energy of the reactants, in kJ/mol."""
    e = {r["molecule"]: float(r["energy_hartree"]) for r in _table("energies.csv")}
    return HARTREE * (sum(e[m] for m in right) - sum(e[m] for m in left))


def charges(name):
    """The calculated charges of a molecule, {number of the atom: charge in e}."""
    return {int(r["atom"]): float(r["charge_e"]) for r in _table("charges.csv") if r["molecule"] == name}


def places(name):
    """The places of the same atoms, in angstroms, in the same order."""
    return [[float(r[k]) for k in "xyz"] for r in _table("charges.csv") if r["molecule"] == name]


def tens(x):
    """The size of a change to the nearest ten, as the text has it."""
    return f"{10 * round(abs(x) / 10):.0f}"


__all__ = ["change", "charges", "places", "tens"]
