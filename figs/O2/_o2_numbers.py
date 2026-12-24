"""The shared numbers of O2: the tables of Section 3.2 of docs/plan/volumes/O2.md, with their sources and their states there. A
figure takes its number from here, so that a corrected value changes on every page. Correct a number here and in the plan in the
same pull request, and say from which source. A value that the plan calls open is not here, or it has the mark "open".
"""

import math

R = 8.314462618e-3                       # kJ/(mol K)
YEAR = 365.25 * 86400                    # seconds

# Table A, the new acids: pKa and its source. The whole numbers are rounded values for a class of substances. The acids of O1 are in
# figs/O1/_o1_numbers.py. "source missing": print no number from this row before it has a source
PKA = {
    "1,3-diketone": (9, "class"), "3-oxo ester": (11, "class"), "1,3-diester": (13, "class"), "aldehyde": (17, "class"),
    "ketone": (19, "class"), "thioester": (21, "source missing"), "ester": (25, "class"),
    "pentane-2,4-dione": (8.95, "iupac2026"), "ethyl 3-oxobutanoate": (10.68, "iupac2026"), "diethyl propanedioate": (13.3, "Bell 1959"),
    "ethanal": (16.7, "Reich"), "1-phenylethanone": (18.3, "Reich"), "acetone": (19.3, "O1"), "ethyl acetate": (25.6, "Amyes 1996"),
    "acetonitrile": (25, "Pearson 1953"), "acetamide C-H": (28.4, "Richard 2002"), "di(propan-2-yl)amine N-H": (36, "Reich"),
    "pyridinium": (5.23, "iupac2026"), "imidazolium": (6.95, "iupac2026"), "pyrrole with a proton": (-3.8, "wikipediapyrrole2026"),
    "trimethylammonium": (9.80, "iupac2026"), "methylammonium": (10.66, "O1"), "ammonium": (9.25, "O1"), "ammonia N-H": (35, "O1"),
    "water": (14.00, "O1"), "ethanol": (15.9, "O1"), "acetic acid": (4.76, "O1"), "phenol": (9.99, "O1")}
ANILINIUM = {"4-amino": 6.16, "4-methoxy": 5.34, "4-methyl": 5.08, "none": 4.60, "4-chloro": 3.98, "4-bromo": 3.86, "4-cyano": 1.74,
             "4-nitro": 1.02}            # iupac2026, the records are in Table A of the plan

# Table B: water on C=O at 25 °C, hydrate over carbonyl form. The first four are the preferred values in Table 1 of Doussin and Monod 2013
# (10.5194/acp-13-11625-2013), read by the writer of Chapter 2. 2-oxoglutaric acid (about 1) is out: its source is missing
HYDRATION = {"methanal": 2000.0, "ethanal": 1.2, "acetone": 0.0020, "pyruvic acid": 1.4}

# Table C: rate constants of hydrolysis at pH 7 and 25 °C in 1/s (Mabey and Mill 1978)
HYDROLYSIS = {
    "phenyl acetate": 2.1e-7, "ethyl acetate": 1.1e-8, "propan-2-yl acetate": 2.6e-9, "tert-butyl acetate": 1.6e-10,
    "methyl chloroacetate": 1.4e-5, "methyl dichloroacetate": 3.0e-4, "acetamide": 5.6e-12, "N-methylacetamide": 5.8e-13}
LADDER = ("acyl chloride", "anhydride", "thioester", "ester", "amide", "carboxylate")

# Table D: measured heats of hydrogenation of gases, in kJ/mol, with their errors (NIST WebBook; Kistiakowsky 1936, corrected to 25 °C)
HYDROGENATION = {"cyclohexene": (-118.6, 0.42), "cyclohexa-1,3-diene": (-229.6, 0.4), "benzene": (-205.3, 0.6)}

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

# Table G: bands of retinal in nm; the first two after Hong and Palczewski 2023. Table H: specific rotations at 20 °C
# (glucose: Isbell and Pigman 1937, Table 3) and the shares of fructose in heavy water at 20 °C (Barclay 2012)
BAND = {"retinal": (380, "Hong 2023"), "retinal, imine with a proton": (440, "Hong 2023"), "rhodopsin": (498, "")}
TURN = {"alpha-glucose": 112.2, "beta-glucose": 18.7, "glucose at equilibrium": 52.7, "sucrose": 66.5, "fructose": -92.0}
FRUCTOSE = {"beta six-ring": 68.2, "alpha six-ring": 2.7, "beta five-ring": 22.4, "alpha five-ring": 6.2, "open": 0.5}

# Chapter 1: the dipole moment of methanal (Nelson, Lide and Maryott 1967) and the length of its C=O (CCCBDB)
METHANAL = {"dipole_D": 2.33, "length_A": 1.205}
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
