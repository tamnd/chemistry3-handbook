"""The shared numbers of A1: the tables of Section 3.2 of docs/plan/volumes/A1.md, with their sources there. A figure takes its
number from here, so that a corrected value changes on every page. Correct a number here and in the plan in the same pull
request, and say from which source.
"""

import math

# Table A: acids in water at 25 °C and zero ionic strength, one value for each proton
PKA = {
    "citric acid": (3.128, 4.761, 6.396), "phosphoric acid": (2.148, 7.199, 12.35), "tartaric acid": (3.036, 4.366),
    "carbon dioxide in water": (6.35, 10.33), "ethanoic acid": (4.757,), "ammonium": (9.25,), "boric acid": (9.236,),
    "phthalic acid": (2.950, 5.408)}
PKW = 14.00

# Table B: EDTA. The six protons, and the decimal logarithm of the constant of the metal with Y4- at 20 °C and 0.1 mol/L
PKA_EDTA = (0.0, 1.5, 2.0, 2.66, 6.16, 10.24)
LOGK_EDTA = {"Mg": 8.79, "Ca": 10.69, "Ba": 7.86, "Ag": 7.32, "Al": 16.3, "Zn": 16.50, "Pb": 18.04, "Cu": 18.80, "Fe(III)": 25.1}

# Table C: potentials against the hydrogen electrode at 25 °C, in V; the formal ones in perchloric acid of 1 mol/L
POTENTIAL = {"iodine": 0.534, "tetrathionate": 0.08, "dichromate": 1.36, "iron": 0.769}
FORMAL = {"iron": 0.767, "cerium": 1.70}

# Table D: solids at 25 °C, and the gravimetric factors
KSP = {"AgCl": 1.8e-10, "BaSO4": 1.1e-10, "AgI": 8.5e-17}
FACTOR = {"Cl in AgCl": 0.24735, "SO4 in BaSO4": 0.41158, "Ag in AgCl": 0.75265}

# Table E: the measured mean activity coefficient of sodium chloride at 25 °C, by the molality in mol/kg
GAMMA_NACL = {0.001: 0.965, 0.01: 0.903, 0.1: 0.779, 0.5: 0.681, 1.0: 0.657, 1.2: 0.655, 2.0: 0.668, 4.0: 0.783, 6.0: 0.986}


def shares(pka, ph):
    """The shares of the forms of an acid that have lost 0, 1, 2 ... protons at a pH."""
    parts, now = [1.0], 1.0
    for k in pka:
        now *= 10 ** (ph - k)
        parts.append(now)
    return [p / sum(parts) for p in parts]


def mean_charge(pka, ph):
    """The mean number of protons that a molecule has lost at a pH."""
    return sum(i * a for i, a in enumerate(shares(pka, ph)))


def davies(charge, strength):
    """The activity coefficient of an ion by the rule of Davies at 25 °C, for an ionic strength in mol/L up to 0.5."""
    r = math.sqrt(strength)
    return 10 ** (-0.509 * charge ** 2 * (r / (1 + r) - 0.3 * strength))


__all__ = ["FACTOR", "FORMAL", "GAMMA_NACL", "KSP", "LOGK_EDTA", "PKA", "PKA_EDTA", "PKW", "POTENTIAL", "davies", "mean_charge",
           "shares"]
