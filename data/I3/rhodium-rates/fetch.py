#!/usr/bin/env python3
"""Rates and bands for the step in which a molecule opens on a metal: typed from the pages that CITATION.md names, and recomputed.

usage:
  python3 -I fetch.py            compute the constants from the barriers and compare with extract/ (--check does the same)
  python3 -I fetch.py --write    the same, and write the files of extract/

The numbers in PRINTED stand on the pages. The program adds what follows from them: k = (kB T / h) exp(dS/R) exp(-dH/(R T)).
The program needs no network and no other package.
"""

import csv
import io
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
KB, H, R = 1.380649e-23, 6.62607015e-34, 8.314462618
# complex, enthalpy and entropy of activation with their errors, constant at 185 degrees as printed
BARRIERS = [("[Rh(CO)2I2]-", 50, 1, -165, 4, "0.046"), ("[RhI(CO)(dppms)]", 41, 1, -166, 4, "0.43")]
# the slope for the second complex at 25 degrees as the page prints it, and the words beside it
PRINTED_SLOPE, PRINTED_WORDS = "1.1e-4", "ca. 40 times larger than that measured for [RhI2(CO)2]-"
# concentration of iodomethane in mol/L, observed constant in 1e-4 per second, read by us from the picture of the page
POINTS = [(0.4, 4.1), (0.8, 8.4), (1.2, 12.1), (1.6, 16.3), (2.4, 26.3), (3.2, 36.3)]
# positive ion beside [Rh(CO)2I2]-, solvent, constant at 25 degrees in 1e-5 L/(mol s)
IONS = [("Bu4N+", "iodomethane and dichloromethane", 2.71), ("C5H5NMe+", "iodomethane", 4.44), ("4-EtC5H4NMe+", "iodomethane", 5.75),
        ("4-PhCH2C5H4NMe+", "iodomethane", 4.94)]
# temperature in kelvin, constant in L/(mol s), its error, for [Rh(CH3COCHCNPhCH3)(CO)(PPh3)] and iodomethane
WARMER = [(288, 0.125, 0.003), (293, 0.188, 0.004), (298, 0.213, 0.005), (303, 0.29, 0.02), (308, 0.44, 0.02)]
# pressure of hydrogen in bar, observed constant per second, its error, for IrI(CO)(PPh3)2 in benzene at 298 K
HYDROGEN = [(3.31, 2.1, 0.2), (4.42, 3.5, 0.4), (5.10, 3.7, 0.5), (6.02, 4.8, 0.3)]
# solvent, temperature in kelvin, constant in L/(mol s), error, for IrI(CO)(PPh3)2 and hydrogen
SOLVENTS = [("benzene with heavy hydrogen", 298, 326, 42), ("benzene", 298, 306, 40), ("chlorobenzene", 298, 430, ""), ("benzene with heavy hydrogen", 315, 600, 30)]
# molecule added to IrCl(CO)(PPh3)2, formula of the product, band or bands of CO per centimetre, oxidation number by the rule
BANDS = [("none", "IrCl(CO)(PPh3)2", "1967", 1), ("O2", "IrCl(CO)(O2)(PPh3)2", "2015", 3), ("SO2", "IrCl(CO)(SO2)(PPh3)2", "2021", ""),
         ("D2", "IrClD2(CO)(PPh3)2", "2034", 3), ("HCl", "IrHCl2(CO)(PPh3)2", "2046", 3), ("CH3I", "IrCl(CH3)I(CO)(PPh3)2", "2047", 3),
         ("Cl2", "IrCl3(CO)(PPh3)2", "2075", 3), ("CO", "IrCl(CO)2(PPh3)2", "1934 1988", 1)]


def k(dh, ds, t):
    return KB * t / H * math.exp(ds / R) * math.exp(-dh * 1e3 / (R * t))


def tables():
    barriers = [["complex", "dH_kJ_mol", "dH_error", "dS_J_mol_K", "dS_error", "k185_printed", "k25_computed", "k185_computed", "TdS25_kJ_mol", "TdS185_kJ_mol"]]
    for name, dh, eh, ds, es, printed in BARRIERS:
        cold, hot = k(dh, ds, 298.15), k(dh, ds, 458.15)
        barriers.append([name, dh, eh, ds, es, printed, f"{cold:.2e}", f"{hot:.3g}", f"{-298.15 * ds / 1e3:.1f}", f"{-458.15 * ds / 1e3:.1f}"])
    a, b = (k(x[1], x[3], 298.15) for x in BARRIERS)
    if not (30 < b / a < 37 and 9 < k(41, -166, 458.15) / k(50, -165, 458.15) < 10):
        raise SystemExit("the ratios have changed")
    slope = sum(x * y for x, y in POINTS) / sum(x * x for x, _ in POINTS) * 1e-4
    page = [["what", "value", "note"], ["slope_printed", PRINTED_SLOPE, "as on the page, L/(mol s), 25 degrees"], ["words_printed", PRINTED_WORDS, "as on the page"],
            ["slope_of_the_points", f"{slope:.2e}", "our line through zero and the six points that we read from the picture"],
            ["from_the_barrier", f"{b:.2e}", "from 41 kJ/mol and -166 J/(mol K)"], ["forty_times", f"{40 * 2.71e-5:.2e}", "40 times 2.71e-5"]]
    return {"barriers.csv": barriers, "page.csv": page,
            "points.csv": [["iodomethane_mol_L", "k_observed_1e-4_per_s"], *map(list, POINTS)],
            "ions.csv": [["positive_ion", "solvent", "k25_1e-5_L_mol_s"], *map(list, IONS)],
            "warmer.csv": [["T_K", "k_L_mol_s", "error"], *map(list, WARMER)],
            "hydrogen.csv": [["pressure_bar", "k_observed_per_s", "error"], *map(list, HYDROGEN)],
            "solvents.csv": [["solvent", "T_K", "k_L_mol_s", "error"], *map(list, SOLVENTS)],
            "bands.csv": [["added", "product", "band_per_cm", "oxidation_number"], *map(list, BANDS)]}


def main():
    bad = 0
    for name, rows in tables().items():
        text = io.StringIO()
        csv.writer(text, lineterminator="\n").writerows(rows)
        path = os.path.join(HERE, "extract", name)
        if "--write" in sys.argv:
            with open(path, "w", encoding="utf-8") as f:
                f.write(text.getvalue())
        with open(path, encoding="utf-8") as f:
            if f.read() != text.getvalue():
                print(f"{name}: not the same as the program")
                bad = 1
    print("eight tables compared")
    return bad


if __name__ == "__main__":
    sys.exit(main())
