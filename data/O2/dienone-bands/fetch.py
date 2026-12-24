#!/usr/bin/env python3
"""The strong band of the dienone with a benzene ring at each end, in three liquids: check the typed numbers.

usage:
  python fetch.py --check     check the numbers, without the network

The source is a page with a table, https://pmc.ncbi.nlm.nih.gov/articles/PMC11758225/. The three numbers were typed from it by hand, so there is no file to get.
"""

import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HC_N = 6.62607015e-34 * 299792458 * 6.02214076e23      # the energy of one mole of light times its wavelength, in J m
# the energies that Chapter 7 prints, in kJ/mol
WANT = {"toluene": 365.8, "acetonitrile": 370.9}


def main():
    with open(os.path.join(HERE, "extract", "bands.csv"), newline="", encoding="utf-8") as f:
        band = {r["liquid"]: float(r["band_nm"]) for r in csv.DictReader(f)}
    faults = 0
    if len(band) != 3 or not all(300 < b < 340 for b in band.values()):
        print("fault: not three bands near 325 nm")
        faults += 1
    for liquid, want in WANT.items():
        energy = HC_N / (band[liquid] * 1e-9) / 1000
        if abs(energy - want) > 0.06:
            print(f"fault: {liquid}: {energy:.2f} kJ/mol")
            faults += 1
    print(len(band), "bands,", len(WANT), "energies")
    return 1 if faults else 0


if __name__ == "__main__":
    if sys.argv[1:] != ["--check"]:
        sys.exit(__doc__)
    sys.exit(main())
