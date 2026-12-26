#!/usr/bin/env python3
"""The two images of iodide from chloride and iodomethane: compare the circles with the largest speed that the energy allows.

usage:
  python3 fetch.py            compute, and show the numbers
  python3 fetch.py --check    the same, and stop with a fault when a circle does not fit

Nothing is fetched: the radii were read from Figure 6 of arXiv 1006.3851.
"""

import csv
import sys
from math import sqrt
from pathlib import Path

EXTRACT = Path(__file__).parent / "extract"
JOULE = 96485.332                                          # J/mol for one eV


def rows(name):
    with open(EXTRACT / name, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def largest(energy, partner, ion):
    """The speed of the ion in m/s, seen from the common centre, when all the energy (eV) is motion. Masses in g/mol."""
    reduced = partner * ion / (partner + ion) / 1000
    return sqrt(2 * energy * JOULE / reduced) * partner / (partner + ion)


def main():
    m = {r["particle"]: float(r["mass_g_per_mol"]) for r in rows("masses.csv")}
    chloromethane = m["C"] + 3 * m["H"] + m["Cl"]
    bad = 0
    for r in rows("two-images.csv"):
        energy = float(r["collision_energy_eV"]) + float(r["energy_set_free_eV"])
        v, read = largest(energy, chloromethane, m["I"]), float(r["outer_circle_m_per_s"])
        print(f"{r['collision_energy_eV']} eV: largest speed {v:.0f} m/s, circle {read:.0f} m/s")
        if abs(v - read) > float(r["error_of_reading_m_per_s"]):
            print("fault: the circle does not fit")
            bad = 1
    sys.exit(bad if "--check" in sys.argv else 0)


if __name__ == "__main__":
    main()
