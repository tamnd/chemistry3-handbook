"""The shared numbers of B1: Tables A to G of Section 3.2 of docs/plan/volumes/B1.md, with their sources there. A figure takes its
number from here, so that a corrected value changes on every page. Correct a number here and in the plan in the same pull
request, and say from which source. A value that the plan calls open is not here.
"""

import math

# Table A: constants
R = 8.314462618e-3                       # kJ/(mol K)
NA = 6.02214076e23                       # 1/mol
T25, T37 = 298.15, 310.15                # K
COULOMB = 1389.35                        # kJ Å/mol: two charges of one proton, divided by the distance in Å and by the permittivity
WATER_PERMITTIVITY = 78.4                # at 25 °C
PH_CELL, PH_BLOOD = 7.2, 7.4
MMHG = 7.50062                           # mmHg in 1 kPa

# Table B: the model bacterium, a rod of 1 µm by 2 µm (Cell Biology by the Numbers). The shares are those of the dry mass
CELL = {"width": 1.0, "length": 2.0, "volume": 1.0, "inside": 0.9, "mass": 1.0, "water": 0.70}       # µm, µm, fL, fL, pg, share
DRY = {"protein": 0.55, "RNA": 0.20, "lipid": 0.10, "DNA": 0.03, "the rest": 0.12}
PROTEIN_MASS, PROTEIN_RESIDUES = 33000.0, 300        # g/mol, residues: a mean protein
WATER_MASS = 18.015                      # g/mol
PROTEIN_VOLUME = 0.73                    # cm³ for 1 g of a folded protein, about: gives the diameter of 4.2 nm

# Table C: pKa at 25 °C, in two sets that must not be mixed. CHAIN is for a chain of amino acids: Thurlkill and others (2006), measured in
# short chains of alanine, and 12.3 for Arg. FREE is for one amino acid without a chain: (acid end, amino end) or (acid end, amino end,
# side chain), from the table "Proteinogenic amino acid" of Wikipedia
CHAIN = {"acid end": 3.67, "Asp": 3.67, "Glu": 4.25, "His": 6.54, "amino end": 8.00, "Cys": 8.55, "Tyr": 9.84, "Lys": 10.40, "Arg": 12.3}
FREE = {"Gly": (2.35, 9.78), "Asp": (1.88, 9.60, 3.65), "Glu": (2.19, 9.67, 4.25), "His": (1.82, 9.17, 6.00), "Lys": (2.18, 8.95, 10.53)}
PLUS_WHEN_FULL = ("His", "Lys", "Arg")   # the others are neutral with the proton and negative without it
GROUP = {**dict.fromkeys(("Ala", "Val", "Leu", "Ile", "Met", "Phe", "Trp", "Pro"), "oily"),
         **dict.fromkeys(("Ser", "Thr", "Asn", "Gln", "Cys", "Tyr", "His"), "polar"),
         "Lys": "plus", "Arg": "plus", "Asp": "minus", "Glu": "minus", "Gly": "none"}
LETTER = {"Ala": "A", "Arg": "R", "Asn": "N", "Asp": "D", "Cys": "C", "Gln": "Q", "Glu": "E", "Gly": "G", "His": "H", "Ile": "I",
          "Leu": "L", "Lys": "K", "Met": "M", "Phe": "F", "Pro": "P", "Ser": "S", "Thr": "T", "Trp": "W", "Tyr": "Y", "Val": "V"}

# Table D: buffers
BUFFER = {"phosphate in a cell": 7.2, "carbon dioxide in blood": 6.1, "acetic acid": 4.76}
BLOOD = {"HCO3-": 24.0, "CO2": 1.2}      # mmol/L

# Table E: the structures, with the resolution in Å
STRUCTURE = {"1UBQ": 1.8, "7RSA": 1.26, "4INS": 1.5, "1HEW": 1.75, "1MBO": 1.6, "2DN2": 1.25, "2DN1": 1.25, "1HWK": 2.22, "5F19": 2.04,
             "1BNA": 1.9}

# Table F: invertase in 1913 (data/P2/michaelis-menten-1913), our fit in Section 6 of the plan: (value, standard error)
SUGAR_1913 = (20.8, 41.6, 83.0, 166.7, 333.0)                        # mmol/L sucrose at the start
WITH_PRODUCTS = {"KM": (16.4, 1.2), "rmax": (0.764, 0.028), "a": 0.0280}                              # mmol/L, mmol/(L min), L/mmol
WITHOUT_PRODUCTS = {"KM": (19.6, 2.4), "rmax": (0.684, 0.036)}
AUTHORS_1913 = {"sucrose": 16.7, "fructose": 58.8, "glucose": 91.0}  # mmol/L

# Table G: energies in kJ/mol
HYDROGEN_BOND = (6, 30)
OILY_SURFACE = -10.0                     # for 1 nm² that goes out of the water, about
ATP_STANDARD = -30.5                     # ATP to ADP and phosphate, pH 7


def thermal(t=T25):
    """RT in kJ/mol at t kelvin: 2.479 at 25 °C, 2.579 at 37 °C."""
    return R * t


def cell_counts():
    """The model bacterium in numbers: molecules of water and of protein, water for each protein, nm between the middles of two
    proteins, nm across one, and the share of the inside that the proteins fill."""
    water = CELL["mass"] * 1e-12 * CELL["water"] / WATER_MASS * NA
    proteins = CELL["mass"] * 1e-12 * (1 - CELL["water"]) * DRY["protein"] / PROTEIN_MASS * NA
    one = PROTEIN_MASS / NA * PROTEIN_VOLUME * 1e21                 # nm³
    room = CELL["inside"] * 1e9                                      # nm³: 1 fL is 1 µm³
    return {"water": water, "protein": proteins, "each": water / proteins, "spacing": (room / proteins) ** (1 / 3),
            "across": (6 * one / math.pi) ** (1 / 3), "filled": proteins * one / room}


def copies(concentration, litres=1e-15):
    """Molecules in a volume, for a concentration in mol/L. In 1 fL one molecule is 1.7 nmol/L."""
    return concentration * litres * NA


def with_proton(ph, pka):
    """The share of a group that holds its proton, from 0 to 1."""
    return 1 / (1 + 10 ** (ph - pka))


def charge(chain, ph):
    """The mean charge at one pH: of a peptide, for a list of names of three letters from the amino end to the acid end (the set CHAIN), or
    of a free amino acid, for one name (the set FREE). The groups count as if each were by itself. His-Glu-Lys-Ala gives +0.17 at pH 7."""
    if isinstance(chain, str):
        acid, amino, *side = FREE[chain]
        groups = [(acid, 1), (amino, 0)] + [(pka, chain not in PLUS_WHEN_FULL) for pka in side]
    else:
        groups = [(CHAIN["acid end"], 1), (CHAIN["amino end"], 0)] + [(CHAIN[n], n not in PLUS_WHEN_FULL) for n in chain if n in CHAIN]
    return sum(with_proton(ph, pka) - minus for pka, minus in groups)


def isoelectric(chain):
    """The pH at which the mean charge is zero."""
    low, high = 0.0, 14.0
    for _ in range(60):
        mid = (low + high) / 2
        low, high = (mid, high) if charge(chain, mid) > 0 else (low, mid)
    return low


def rate(s, km, rmax, inhibitor=0.0, ki=math.inf):
    """The law of Chapter 8, with a competitive inhibitor from Chapter 9."""
    return rmax * s / (km * (1 + inhibitor / ki) + s)
