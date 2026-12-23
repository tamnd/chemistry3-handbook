"""The shared numbers of O2: the tables of Section 3.2 of docs/plan/volumes/O2.md, with their sources and their states there. A
figure takes its number from here, so that a corrected value changes on every page. Correct a number here and in the plan in the
same pull request, and say from which source. A value that the plan calls open is not here, or it has the mark "open".
"""

import math

R = 8.314462618e-3                       # kJ/(mol K)
YEAR = 365.25 * 86400                    # seconds

# Table A, the new acids: pKa and the table that has it. "class": a rounded value for a class of substances. The acids of O1 are in
# figs/O1/_o1_numbers.py; do not mix the rows of two tables in one computation
PKA = {
    "1,3-diketone": (9, "class"), "3-oxo ester": (11, "class"), "1,3-diester": (13, "class"), "aldehyde": (17, "class"),
    "ketone": (19, "class"), "thioester": (21, "class"), "ester": (25, "class"), "nitrile": (25, "class"),
    "dialkylamide": (30, "class"), "dialkylamine N-H": (36, "class"), "pyridinium": (5.25, "open text 24.1"),
    "imidazolium": (6.95, "open text 24.1"), "pyrrolinium": (0.4, "open text 24.1"), "trimethylammonium": (9.80, "iupac2026"),
    "methylammonium": (10.66, "O1"), "ammonium": (9.25, "O1"), "ammonia N-H": (35, "O1"), "water": (14.00, "O1"), "ethanol": (15.9, "O1"),
    "acetic acid": (4.76, "O1"), "phenol": (9.99, "O1")}
ANILINIUM = {"4-amino": 6.15, "4-methoxy": 5.34, "4-methyl": 5.08, "none": 4.63, "4-chloro": 3.98, "4-bromo": 3.86, "4-cyano": 1.74,
             "4-nitro": 1.00}            # open text, Table 24.2

# Table B: water on C=O at 25 °C, hydrate over carbonyl form. The first papers of the first three are not opened yet
HYDRATION = {"methanal": 2000.0, "ethanal": 1.0, "acetone": 0.001, "pyruvic acid": 1.5, "2-oxoglutaric acid": 1.0}

# Table C: rate constants of hydrolysis at pH 7 and 25 °C in 1/s (Mabey and Mill 1978)
HYDROLYSIS = {
    "phenyl acetate": 2.1e-7, "ethyl acetate": 1.1e-8, "propan-2-yl acetate": 2.6e-9, "tert-butyl acetate": 1.6e-10,
    "methyl chloroacetate": 1.4e-5, "methyl dichloroacetate": 3.0e-4, "acetamide": 5.6e-12, "N-methylacetamide": 5.8e-13}
LADDER = ("acyl chloride", "anhydride", "thioester", "ester", "amide", "carboxylate")

# Table D: measured heats of hydrogenation of gases, in kJ/mol, with their errors (NIST WebBook)
HYDROGENATION = {"cyclohexene": (-118.0, 6.0), "cyclohexa-1,3-diene": (-229.6, 0.4), "benzene": (-205.3, 0.6)}

# Table E: enol over keto form. Acetone is open and has no number here
ENOL = {"ethanal": 5.8e-7, "pentane-2,4-dione": 0.27}

# Table F: the two dozen, as (reaction, chapter, moves in order)
DOZENS = (
    ("aldehyde and water give a hydrate", 2, "A"), ("aldehyde and alcohol give a hemiacetal", 2, "A"),
    ("hemiacetal and alcohol give an acetal", 2, "L A"), ("acetal and water give the aldehyde back", 2, "L A L"),
    ("aldehyde and primary amine give an imine", 3, "A L"), ("ketone and secondary amine give an enamine", 3, "A L H"),
    ("imine and water give the aldehyde back", 3, "A L"), ("hydride and ketone give an alcohol", 4, "A"),
    ("a carbon-metal reagent and an aldehyde give an alcohol", 4, "A"),
    ("a carbon-metal reagent and an ester give a tertiary alcohol", 4, "A L A"), ("ylide and aldehyde give an alkene", 4, "A L*"),
    ("anhydride and alcohol give an ester", 5, "A L"), ("acid and alcohol give an ester, with acid", 5, "A L"),
    ("ester and hydroxide give a carboxylate", 5, "A L"), ("ester and amine give an amide", 5, "A L"),
    ("amide and water give acid and amine", 5, "A L"), ("ketone becomes enol", 6, "H"),
    ("ketone, a base and a haloalkane give a longer ketone", 6, "H E"), ("two aldehydes give an aldol", 7, "H E"),
    ("an aldol loses water and gives an enone", 7, "H L*"), ("two esters and a base give a 3-oxo ester", 7, "H E L H"),
    ("a fatty acid grows by two carbons: the joining step", 7, "E* L"), ("a thiol adds to an enone at the far end", 8, "A"),
    ("a 1,3-diester, a base and an enone join at the far end", 8, "H E"))

# Table G: bands of retinal in nm; the first two are open. Table H: specific rotations
BAND = {"retinal": (380, "open"), "retinal, imine with a proton": (440, "open"), "rhodopsin": (498, "")}
TURN = {"alpha-glucose": 112.2, "beta-glucose": 18.7, "glucose at equilibrium": 52.6, "sucrose": 66.5, "fructose": -92.0}
FRUCTOSE = {"beta six-ring": 68.0, "alpha six-ring": 2.7, "beta five-ring": 22.4, "alpha five-ring": 6.2, "open": 0.5}

# Chapter 1: the dipole moment of methanal and the length of its C=O (Nelson, Lide and Maryott 1967; the length from the plan, Section 5.1)
METHANAL = {"dipole_D": 2.330, "length_A": 1.208}
DEBYE = 3.33564e-30                      # C m
CHARGE = 1.602176634e-19                 # C


def share(constant):
    """The share of the form that stands above the line of a constant."""
    return constant / (1 + constant)


def height(constant, celsius=25.0):
    """The Gibbs energy of a constant, in kJ/mol."""
    return -R * (celsius + 273.15) * math.log(constant)


def half_life(name):
    """The half-life of an acyl compound at pH 7 and 25 °C, in seconds."""
    return math.log(2) / HYDROLYSIS[name]
