"""Shared by the figures of F3, Chapter 13, sections 13.5 and 13.6: the tables of CODATA by year, exact products, and budgets.

The older values are typed from the archive of NIST (allascii_1998.txt to allascii_2014.txt), the value of 2017 from data/F3/bartl-2017.
"""

import math

from _f3_13 import CONST, NA

# The Avogadro constant in the tables of CODATA: (year, value, standard uncertainty), in 1e23 per mole
BY_YEAR = [(1998, 6.02214199, 0.00000047), (2002, 6.0221415, 0.0000010), (2006, 6.02214179, 0.00000030), (2010, 6.02214129, 0.00000027),
           (2014, 6.022140857, 0.000000074), (2017, 6.022140758, 0.000000062)]
GONE = [((v * 1e23 / NA - 1) * 1e9, u * 1e23 / NA * 1e9) for _, v, u in BY_YEAR]          # (distance from the fixed number, uncertainty) in 1e-9
assert [(round(d), round(u)) for d, u in GONE] == [(204, 78), (123, 166), (171, 50), (88, 45), (16, 12), (0, 10)]

K_B, E, M_U = float(CONST["k_B"]["value"]), float(CONST["e"]["value"]), float(CONST["m_u"]["value"])
R, F = NA * K_B, NA * E
assert f"{R:.9f}" == "8.314462618" and f"{F:.5f}" == "96485.33212"
assert f"{12 * M_U * NA * 1000:.10f}" == "12.0000000126"
assert round((105 + 35) / 30, 1) == 4.7                                                   # the change of M_u from 2018 to 2022 in uncertainties of 2018

# One gram of copper: relative uncertainties in parts in a million
COPPER = {"number of atoms in a mole": 0.0, "molar mass of copper": 0.003 / math.sqrt(3) / 63.546 * 1e6, "balance, 0.1 mg": 100.0}
TOTAL_CU = math.sqrt(sum(v * v for v in COPPER.values()))
assert (round(COPPER["molar mass of copper"]), round(TOTAL_CU)) == (27, 104)
ATOMS_CU = NA / 63.546
assert f"{ATOMS_CU:.4e}" == "9.4768e+21" and f"{ATOMS_CU * TOTAL_CU * 1e-6:.1e}" == "9.8e+17"

# The gas in a syringe: n = pV/(RT), relative standard uncertainties in percent
GAS = {"volume, 50.0(5) mL": 1.0, "pressure, 101.3(2) kPa": 100 * 0.2 / 101.3, "temperature, 295.0(5) K": 100 * 0.5 / 295, "gas constant": 0.0}
N_GAS = 101.3e3 * 50.0e-6 / (R * 295.0)
U_GAS = math.sqrt(sum(v * v for v in GAS.values()))
assert f"{N_GAS * 1000:.3f}" == "2.065" and f"{U_GAS:.2f}" == "1.03" and f"{N_GAS * U_GAS * 10:.3f}" == "0.021"

CUTS = [(s, abs(float(s) / R - 1)) for s in ("8", "8.3", "8.31", "8.314", "8.3145")]       # what cutting R to these digits costs
assert [f"{c:.1e}" for _, c in CUTS] == ["3.8e-02", "1.7e-03", "5.4e-04", "5.6e-05", "4.5e-06"]

__all__ = ["ATOMS_CU", "BY_YEAR", "COPPER", "CUTS", "E", "F", "GAS", "GONE", "K_B", "M_U", "N_GAS", "R", "TOTAL_CU", "U_GAS"]
