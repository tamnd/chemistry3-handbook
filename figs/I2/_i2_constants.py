"""Tables F and G of docs/plan/volumes/I2.md, Section 3.2: constants of ammonia, en, EDTA and the halides at 25 °C and ionic strength 0, from
two files of the program PHREEQC in the public domain. The Tables F and G of _i2_numbers.py are of the first form of the plan and no figure
takes them: their source cannot be opened by a reader of this book as it is. They stay there until the last chapter of I2 is on main, because
each change of that file makes the record of every picture of the volume old.

Run the file to check it.
"""

import math

R = 8.314462618e-3                       # kJ/(mol K)
T0 = 298.15

# Table F: log beta at 25 °C and ionic strength 0: {(metal, ligand): (log beta_1, log beta_2, ...)}. BETA and HEAT are from minteq.v4.dat of
# PHREEQC, with 9.244 for each ammonium. BETA_LLNL is llnl.dat of the same program, and a place without a value is None. A figure takes one of
# the two files and does not mix them. HEAT in kJ/mol belongs to the same place of BETA. The heats of ammonia in minteq.v4.dat are left out: one
# sign in the file does not fit
BETA = {
    ("Ni", "NH3"): (2.73, 4.89), ("Cu", "NH3"): (4.01,), ("Ag", "NH3"): (3.31, 7.22), ("Mn", "en"): (2.74, 4.8), ("Fe", "en"): (4.26, 7.73, 10.17),
    ("Co", "en"): (5.5, 10.1, 13.2), ("Ni", "en"): (7.32, 13.5, 17.6), ("Cu", "en"): (10.5, 19.6), ("Zn", "en"): (5.66, 10.6, 13.9)}
HEAT = {("Mn", "en"): (-11.7, -25.1), ("Co", "en"): (-28.0, -58.5, -92.8), ("Ni", "en"): (-37.7, -76.6, -117.2), ("Cu", "en"): (-52.7, -105.4),
        ("Zn", "en"): (-29.3, -48.1, -71.5)}
BETA_LLNL = {("Ni", "NH3"): (None, 5.06, None, None, None, 8.73), ("Cu", "NH3"): (4.04, 7.45, 10.27), ("Zn", "NH3"): (2.05, 4.26, 6.47, 8.37)}
EDTA = {"Mg": 10.57, "Ca": 12.42, "Mn": 15.6, "Fe(II)": 16.0, "Co": 18.17, "Ni": 20.1, "Cu": 20.5, "Zn": 18.0, "Al": 19.1, "Fe(III)": 27.7}
EDTA_HEAT = {"Mg": 13.8, "Ca": -25.5, "Mn": -19.2, "Fe(II)": -16.7, "Co": -15.0, "Ni": -31.0, "Cu": -34.7, "Zn": -19.2, "Al": 52.7, "Fe(III)": -11.3}

# Table G: log K_1 of halides at 25 °C and ionic strength 0 (minteq.v4.dat): F, Cl, Br, I. The figures of Chapter 9 read the longer table in
# data/I2/halide-constants, and a check of that chapter compares the two
HALIDES = {
    "Al3+": (7.00, None, None, None), "Cr3+": (5.20, 0.11, -2.02, -4.74), "Fe3+": (6.04, 1.48, None, None), "Mn2+": (1.60, 0.10, None, None),
    "Co2+": (1.50, 0.54, None, None), "Ni2+": (1.40, 0.41, 0.50, None), "Cu2+": (1.80, 0.20, None, None), "Zn2+": (1.30, 0.40, -0.07, -2.04),
    "Pb2+": (1.85, 1.55, 1.70, 2.00), "Cd2+": (1.20, 1.98, 2.15, 2.28), "Ag+": (0.40, 3.31, 4.60, 6.60), "Sn2+": (4.49, 1.64, 1.16, None),
    "Hg2+": (1.57, 7.30, 9.61, 13.41), "Na+": (-0.20, None, None, None), "Mg2+": (2.05, None, None, None), "Ca2+": (1.04, None, None, None)}
MERCURY_HEAT = (4.0, -23.0, -42.2, -71.5)                                    # kJ/mol
ALUMINIUM_FLUORIDE = {"logK": 7.00, "heat": 4.6}                             # kJ/mol


def energy(log_constant, kelvin=T0):
    """The standard Gibbs energy of a decimal logarithm, in kJ/mol."""
    return -R * kelvin * math.log(10) * log_constant


def check():
    for key, heats in HEAT.items():
        assert len(heats) == len(BETA[key])
    assert all(b > a for row in BETA.values() for a, b in zip(row, row[1:])) and set(EDTA) == set(EDTA_HEAT)
    assert round(energy(BETA_LLNL["Ni", "NH3"][-1]) - energy(BETA["Ni", "en"][-1])) == 51                 # two files, one ionic strength
    a = ALUMINIUM_FLUORIDE
    assert a["logK"] == HALIDES["Al3+"][0] and round(a["heat"] - energy(a["logK"]), 1) == 44.6            # T times the entropy
    assert all(len(row) == 4 for row in HALIDES.values())
    assert round(energy(HALIDES["Hg2+"][3]) - energy(HALIDES["Hg2+"][1])) == -35


if __name__ == "__main__":
    check()
    print("the constants of I2: checked")
