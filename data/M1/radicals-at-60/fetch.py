#!/usr/bin/env python3
"""Radical growth of four monomers between 50 and 90 °C (Alghamdi and Russell 2024): check the typed numbers.

usage:
  python3 -I fetch.py --check   check the numbers, without the network

There is no download: the numbers stand in three tables of an open page, and the page changes its bytes with each call.
"""

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
R = 8.314462618e-3
MONOMER, INITIATOR = 0.67, 0.05  # mol/L
SHARE = {"MMA": 0.63, "BMA": 0.63, "DMA": 0.63, "ST": 0.1}  # the deaths that hand over a hydrogen atom
faults = []


def table(folder, name):
    with open(os.path.join(HERE, folder, name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def slope(points):
    """The activation energy in kJ/mol of a straight line through ln(value) against 1/T."""
    x = [1 / (t + 273.15) for t, _ in points]
    y = [math.log(v) for _, v in points]
    a, b = sum(x) / len(x), sum(y) / len(y)
    return -R * sum((p - a) * (q - b) for p, q in zip(x, y)) / sum((p - a) ** 2 for p in x)


def check():
    for name in ("runs", "energies"):
        if table("extract", name) != table("typed-again", name):
            faults.append(f"{name}: the two typings are not the same")
    energy = {(r["quantity"], r["material"]): r for r in table("extract", "energies")}

    def constant(quantity, material, celsius):
        r = energy[quantity, material]
        return float(r["factor"]) * math.exp(-float(r["energy_kj_per_mol"]) / R / (celsius + 273.15))

    runs = [r for r in table("extract", "runs") if r["initiator"] == "AIBN"]
    for r in runs:
        t, first, kt = float(r["celsius"]), float(r["k_o_per_s"]), float(r["k_t_l_per_mol_s"])
        births = constant("f", "AIBN", t) * constant("k_d", "AIBN", t) * INITIATOR
        level = first / constant("k_p", r["monomer"], t)
        if abs(births / level**2 / kt - 1) > 0.05:
            faults.append(f"{r['monomer']} at {t}: k_t comes out as {births / level**2:.3g} and not {kt:.3g}")
        units = 2 * first * MONOMER / (2 * births) / (1 + SHARE[r["monomer"]])
        if abs(units - float(r["dp_n_computed"])) > max(0.8, 0.05 * units):
            faults.append(f"{r['monomer']} at {t}: the length comes out as {units:.1f} and not {r['dp_n_computed']}")
    for m in SHARE:
        part = [r for r in runs if r["monomer"] == m]
        print(m, "speed {:.1f} kJ/mol, length {:.1f} kJ/mol from {} runs".format(
            *(slope([(float(r["celsius"]), float(r[c])) for r in part]) for c in ("k_o_per_s", "dp_n_computed")), len(part)))
    for f in faults:
        print("fault:", f)


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    check()
    sys.exit(1 if faults else 0)
