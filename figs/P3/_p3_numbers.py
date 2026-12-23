"""The shared numbers of P3: the tables of Section 3.2 of docs/plan/volumes/P3.md, with their sources there. A figure takes its
number from here, so that a corrected value changes on every page. Correct a number here and in the plan in the same pull
request, and say from which source.
"""

import math

R = 8.314462618                          # J/(mol K)
P0 = 100000.0                            # Pa, the standard pressure
ATM = 101325.0                           # Pa

# Table A: at 298.15 K, (enthalpy of formation in kJ/mol, standard entropy in J/(mol K)); CODATA key values, as in
# thermo/codata.yaml. Diamond is from Bulletin 2131 of the USGS.
A = {
    "H2(g)": (0.0, 130.680), "N2(g)": (0.0, 191.609), "O2(g)": (0.0, 205.152), "graphite": (0.0, 5.74), "diamond": (1.9, 2.38),
    "H2O(l)": (-285.830, 69.95), "H2O(g)": (-241.826, 188.835), "NH3(g)": (-45.94, 192.77), "CO(g)": (-110.53, 197.660),
    "CO2(g)": (-393.51, 213.785)}

# Table B: water. Heats in kJ/mol, heat capacity in J/(mol K); vapour pressure in bar by the temperature in °C
FUSION, VAPOUR_100, VAPOUR_25, CP_WATER, M_WATER = 6.01, 40.65, 44.0, 75.3, 18.015
VAPOUR = {0: 0.0061, 20: 0.0234, 25: 0.0317, 40: 0.0739, 50: 0.124, 80: 0.474, 100: 1.01, 120: 1.99, 150: 4.76}

# Table C: critical temperature in K, critical pressure in bar, acentric factor
CRITICAL = {"N2": (126.19, 33.96, 0.0372), "H2": (33.15, 12.96, -0.219), "NH3": (405.56, 113.63, 0.256),
            "CO2": (304.13, 73.77, 0.2239)}

# Table D: N2 + 3 H2 = 2 NH3 from the JANAF tables: temperature in °C: (enthalpy in kJ/mol, entropy in J/(mol K))
AMMONIA = {25: (-91.80, -198.1), 300: (-101.99, -222.9), 350: (-103.37, -225.2), 400: (-104.62, -227.1),
           450: (-105.74, -228.7), 500: (-106.75, -230.1)}

# Table E: CO + H2O = CO2 + H2 from the JANAF tables: temperature in K: Gibbs energy in kJ/mol
WATER_GAS = {298.15: -28.64, 500: -20.47, 700: -13.07, 900: -6.25, 1000: -3.02, 1100: 0.11, 1300: 6.11, 1500: 11.83}


def factor(energy, kelvin=298.15):
    """Table G: an energy in kJ/mol as a factor in an equilibrium constant."""
    return math.exp(1000 * energy / (R * kelvin))


def constant(gibbs, kelvin):
    """The equilibrium constant from a standard Gibbs energy in kJ/mol."""
    return math.exp(-1000 * gibbs / (R * kelvin))


__all__ = ["A", "AMMONIA", "ATM", "CP_WATER", "CRITICAL", "FUSION", "M_WATER", "P0", "R", "VAPOUR", "VAPOUR_100", "VAPOUR_25",
           "WATER_GAS", "constant", "factor"]
