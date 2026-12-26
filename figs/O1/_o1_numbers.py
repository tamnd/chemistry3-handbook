"""The shared numbers of O1: the tables of Section 3.2 of docs/plan/volumes/O1.md, with their sources there. A figure takes its
number from here, so that a corrected value changes on every page. Correct a number here and in the plan in the same pull
request, and say from which source.
"""

import math

R = 8.314462618e-3                       # kJ/(mol K)

# Table A: acids in water at 25 °C. "t": from an open table or page, named in Chapter 3; "u": uncertain in the IUPAC data; "P2": the value of P2
PKA = {
    "hydrogen chloride": (-7.0, "t"), "oxonium": (0.0, "t"), "trifluoroethanoic acid": (0.52, ""),
    "trichloroethanoic acid": (0.51, ""), "dichloroethanoic acid": (1.35, ""), "fluoroethanoic acid": (2.58, ""),
    "chloroethanoic acid": (2.87, ""), "bromoethanoic acid": (2.90, ""), "iodoethanoic acid": (3.17, ""),
    "methanoic acid": (3.74, ""), "anilinium": (4.60, ""), "ethanoic acid": (4.76, ""), "propanoic acid": (4.88, ""),
    "carbon dioxide in water": (6.35, "P2"), "benzenethiol": (6.62, ""), "4-nitrophenol": (7.16, ""), "ammonium": (9.25, "P2"),
    "hydrogen cyanide": (9.21, "t"), "phenol": (9.99, ""), "ethanethiol": (10.61, ""), "methylammonium": (10.66, ""),
    "2,2,2-trifluoroethanol": (12.37, ""), "water": (14.00, "P2"), "methanol": (15.5, "u"), "ethanol": (15.9, "u"),
    "2-methylpropan-2-ol": (19.2, "u"), "propan-2-one": (19.3, "t"), "ethyne": (25.0, "t"), "ammonia": (35.0, "t"),
    "ethene": (44.0, "t"), "methane": (56.0, "t")}

# Table B: the energy to break a bond into two radicals, at 298 K, in kJ/mol
BOND = {
    "methyl-H": 439, "primary-H": 423, "secondary-H": 413, "tertiary-H": 404, "allylic-H": 372, "benzylic-H": 376,
    "vitamin E-H": 323, "ethynyl-H": 558, "vinyl-H": 463, "phenyl-H": 472, "Cl-Cl": 242.6, "Br-Br": 193, "H-Cl": 431.6,
    "H-Br": 366}

# Table C: heats of formation of the gases at 298 K, in kJ/mol
FORMATION = {
    "ethane": -84.0, "propane": -104.7, "butane": -125.6, "2-methylpropane": -134.2, "pentane": -146.8, "ethene": 52.4,
    "propene": 20.4, "but-1-ene": -0.6, "(Z)-but-2-ene": -7.7, "(E)-but-2-ene": -10.8, "2-methylpropene": -17.9,
    "buta-1,3-diene": 108.8, "penta-1,4-diene": 106.3, "ethyne": 227.4, "cyclopropane": 53.3, "cyclopentane": -76.4,
    "cyclohexane": -123.1, "oxirane": -52.6, "oxolane": -184.2, "methoxymethane": -184.1, "ethoxyethane": -252.2,
    "ethanol": -234.0, "1-bromopropane": -92.0, "2-bromopropane": -98.5, "hydrogen bromide": -36.3}

# Table D: energies of shape, in kJ/mol, over the lowest shape
SHAPE = {
    "ethane eclipsed": 12.5, "butane gauche": 3.8, "butane gauche in the gas": 2.8, "butane eclipsed": 16.0,
    "butane eclipsed, ends together": 19.0, "twist": 21.0, "boat": 25.0, "half-chair": 43.0, "methylcyclohexane axial": 7.3}
AXIAL = {g: round(4.184 * v, 2) for g, v in
         (("F", 0.15), ("Cl", 0.43), ("Br", 0.38), ("OH", 0.87), ("CH3", 1.7), ("C2H5", 1.75))}

# Table E: rates of the school of London at 55 °C: the hydrolysis in 80 % ethanol in 1/s, the same with hydroxide in
# L/(mol s), and the substitution by ethoxide in dry ethanol in L/(mol s). None: not measured or not measurable
RATE = {
    "bromomethane": (0.349e-5, 2140e-5, 34.4e-3), "bromoethane": (0.139e-5, 171e-5, 1.95e-3),
    "1-bromopropane": (None, None, 0.547e-3), "1-bromo-2-methylpropane": (None, None, 0.058e-3),
    "1-bromo-2,2-dimethylpropane": (None, None, 8.26e-9), "2-bromopropane": (0.237e-5, 4.75e-5, None),
    "2-bromo-2-methylpropane": (1010e-5, None, None)}


def ratio(difference, celsius=25.0):
    """Table F: a difference of heights in kJ/mol as a ratio of rates or of amounts."""
    return math.exp(difference / (R * (celsius + 273.15)))


def constant(old, new):
    """The constant of a proton transfer from the acid `old` to the base of the acid `new`."""
    return 10 ** (PKA[new][0] - PKA[old][0])


__all__ = ["AXIAL", "BOND", "FORMATION", "PKA", "R", "RATE", "SHAPE", "constant", "ratio"]
