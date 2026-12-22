"""The home lab of P2, Chapter 4: what the table promises for five powders in water, and one simulated set of readings.

The readings are simulated. No person has done the lab yet. The program takes the enthalpy from NBS Technical Note 270 for the
strength of the solution in the cup, lets 3 percent of the heat leak, and adds a random scatter of 0.1 K to each of the two
readings of a run.
"""

import random
import statistics
from typing import NamedTuple

from _p2_04 import T0, of

SPECIFIC = 4.18          # J/(g K), as for water
CUP = 15.0               # J/K, two light cups and a thermometer: the choice of Chapter 3
LEAK, SCATTER, RUNS, WATER_G = 0.03, 0.1, 3, 50.0
MOLAR = {"NaCl": 58.44, "Epsom": 246.47, "Baking": 84.01, "Dry": 105.99, "Crystals": 286.14}                    # g/mol


class Powder(NamedTuple):
    name: str            # the words of the page
    grams: float
    terms: tuple         # the equation, for `of`


NA, CARBONATE, WATER1 = "Na+(aq)", "CO3^2-(aq)", "H2O(l)"
POWDERS = {
    "NaCl": Powder("table salt", 5.0, ((1, NA), (1, "Cl-(aq)"), (-1, "NaCl(cr)"))),
    "Epsom": Powder("Epsom salt", 5.0, ((1, "Mg^2+(aq)"), (1, "SO4^2-(aq)"), (7, WATER1), (-1, "MgSO4.7H2O(cr)"))),
    "Baking": Powder("baking soda", 3.0, ((1, NA), (1, "HCO3-(aq)"), (-1, "NaHCO3(cr)"))),
    "Dry": Powder("washing soda, dry", 5.0, ((2, NA), (1, CARBONATE), (-1, "Na2CO3(cr)"))),
    "Crystals": Powder("washing soda, crystals", 5.0, ((2, NA), (1, CARBONATE), (10, WATER1), (-1, "Na2CO3.10H2O(cr)"))),
}
DH_FAR = {k: of("dfH", *p.terms) for k, p in POWDERS.items()}                   # kJ/mol, for a solution with much water
DS = {k: of("S", *p.terms) for k, p in POWDERS.items()}                         # J/(mol K)
MOLES = {k: p.grams / MOLAR[k] for k, p in POWDERS.items()}

# The enthalpy of formation in kcal/mol, in the solution with n mol of water for each mole, and of the powder. The report gives
# them for each n: 270-8, page 25 (NaCl), 38 and 39 (Na2CO3), 39 (NaHCO3); 270-6, pages 17 and 18 (MgSO4).
CAL, H2O_KCAL, M_H2O = 4.184, -68.315, 18.015
STRENGTH = {
    "NaCl": ({30: -97.496, 40: -97.425}, -98.268, 0),
    "Epsom": ({100: -327.59, 200: -327.74}, -809.92, 7),
    "Baking": ({75: -222.842, 100: -222.792}, -227.25, 0),
    "Dry": ({55.5: -277.045, 75: -276.808}, -270.24, 0),
    "Crystals": ({150: -276.416, 200: -276.292}, -975.46, 10),
}


def heat(k):
    """The enthalpy of dissolving in kJ/mol for the cup of the lab, on a straight line between two lines of the report."""
    lines, solid, own_water = STRENGTH[k]
    n = WATER_G / M_H2O / MOLES[k] + own_water                                  # water for one mole of the salt, at the end
    (n0, h0), (n1, h1) = sorted(lines.items())
    assert n0 <= n <= n1
    return (h0 + (h1 - h0) * (n - n0) / (n1 - n0) + own_water * H2O_KCAL - solid) * CAL


DH = {k: heat(k) for k in POWDERS}
CP = {k: SPECIFIC * (WATER_G + p.grams) + CUP for k, p in POWDERS.items()}      # J/K
PROMISE = {k: -DH[k] * 1000 * MOLES[k] / CP[k] for k in POWDERS}                # K, with no leak

rnd = random.Random(4)
READ = {}                                                                       # (start, farthest) in °C, for three runs
for k in POWDERS:
    READ[k] = []
    for _ in range(RUNS):
        start = 22.0 + rnd.uniform(-0.6, 0.6)
        READ[k].append((round(start + rnd.gauss(0, SCATTER), 1), round(start + PROMISE[k] * (1 - LEAK) + rnd.gauss(0, SCATTER), 1)))
DT = {k: [round(b - a, 1) for a, b in v] for k, v in READ.items()}
MEAN = {k: statistics.mean(v) for k, v in DT.items()}
U_MEAN = SCATTER * 2 ** 0.5 / RUNS ** 0.5                                       # K, for the mean of three runs
OWN = {k: -CP[k] * MEAN[k] / MOLES[k] / 1000 for k in POWDERS}                  # kJ/mol, what the cup gives
U_OWN = {k: CP[k] * U_MEAN / MOLES[k] / 1000 for k in POWDERS}

# The numbers that the page prints.
ORDER = ("NaCl", "Epsom", "Baking", "Dry", "Crystals")
assert [f"{MEAN[k]:+.1f}" for k in ORDER] == ["-1.3", "-1.4", "-2.8", "+5.3", "-4.5"]
assert [f"{OWN[k]:.1f} {U_OWN[k]:.1f}" for k in ORDER] == ["3.6 0.2", "17.3 1.0", "18.3 0.5", "-27.5 0.4", "63.5 1.1"]
assert [f"{DH[k]:.1f}" for k in ORDER] == ["3.3", "17.0", "18.5", "-28.3", "66.7"]
assert [f"{OWN[k] * 1000 / T0:.0f}" for k in ORDER] == ["12", "58", "61", "-92", "213"]
assert f"{DH_FAR['Epsom']:.1f} {DS['Dry']:.1f} {of('dfG', *POWDERS['Epsom'].terms):+.0f}" == "11.8 -73.9 +12"
assert f"{CP['Baking']:.0f}" == "237"
assert f"{CP['NaCl']:.0f} {U_MEAN:.2f} {1000 / CP['NaCl']:.0f}" == "245 0.08 4"
assert round(DH_FAR["Epsom"] - T0 * DS["Epsom"] / 1000) == 12                   # the other way through the table: 12.0, not 12.3
