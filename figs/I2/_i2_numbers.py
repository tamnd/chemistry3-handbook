"""The shared numbers of I2: Tables A to I of docs/plan/volumes/I2.md, Section 3.2, with their sources and their open places there.
A figure takes its number from here, so that a corrected value changes on every page. Correct a number here and in the plan in the
same pull request, and say from which source. Table J, the characters, is _i2_symmetry.py.

Left out, because a figure needs more than one number of them or the plan still has to look something up: the hexol ion of Table B, the heats
of copper with ammonia and with en (Table F has them without a clear strength).

A constant always has its ionic strength beside it. Never take the difference of two constants of different strengths.

Run the file to check it: the moments, the humps, the times and the heights are worked out again.
"""

import math

R = 8.314462618e-3                       # kJ/(mol K)
KB_H = 1.380649e-23 / 6.62607015e-34     # Boltzmann's constant over Planck's, 1/(K s)
KJ = 0.0119626566                        # kJ/mol for 1 cm^-1
T0 = 298.15

# Table A: Werner and Miolati 1893, molar conductivity at 25 °C in the unit of the paper: (formula, ions, value, litres for one formula).
# The formulas are in the order of F4. A salt that changes in water has its first reading, and SLOW has the later ones: (minutes, value)
SALTS = (
    ("[Pt(NH3)6]Cl4", 5, 522.9, 1000), ("[Co(NH3)6]Br3", 4, 426.9, 1000), ("[Co(NH3)5(H2O)]Br3", 4, 412.9, 1000),
    ("[CoBr(NH3)5]Br2", 3, 257.6, 1000), ("[Co(NO2)(NH3)5]Br2", 3, 236.8, 1000), ("[PtCl2(NH3)4]Cl2", 3, 228.9, 1000),
    ("[Pt(NH3)4]Cl2", 3, 260.8, 1000), ("K2[PtCl4]", 3, 267.6, 1000), ("K2[PtCl6]", 3, 256.8, 1024), ("[Co(CO3)(NH3)4]Br", 2, 106.0, 1000),
    ("K[Co(NO2)4(NH3)2]", 2, 99.3, 1000), ("K[PtCl3(NH3)]", 2, 106.8, 1000), ("K[PtCl5(NH3)]", 2, 108.5, 125),
    ("[Co(NO2)3(NH3)3]", 0, 7.4, 500), ("cis-[PtCl2(NH3)2]", 0, 1.17, 1000), ("trans-[PtCl4(NH3)2]", 0, 3.52, 1000),
    ("cis-[PtCl4(NH3)2]", 0, 6.99, 1000))
NOT_FIRST = {"trans-[PtCl2(NH3)2]": 22.4}       # it dissolves so slowly that the water had to be warmed: no reading at once, so no count of ions
SLOW = {"cis-[PtCl2(NH3)2]": ((0, 1.17), (30, 11.03), (180, 21.87)), "trans-[PtCl4(NH3)2]": ((0, 3.52), (60, 33.40)),
        "cis-[PtCl4(NH3)2]": ((0, 6.99), (15, 20.52)), "K[PtCl5(NH3)]": ((0, 108.5), (360, 211.8)),
        # the green salt in 500 L; the last value has no time in the paper
        "[CoBr2(NH3)4]Br": ((0, 190.6), (5, 288.0), (10, 325.5), (15, 340.7), (20, 347.8), (40, 363.5), (None, 379.6))}

# Table B: distances from the metal in pm: {complex: ((what, values), ..., COD record, kelvin or None)}. The records are public domain
DISTANCES = {
    "[Co(en)3]3+": ((("Co-N", (195.0, 198.1)),), 2200710, 123),
    "[Co(NO2)(NH3)5]2+": ((("Co-NO2", (192.5,)), ("Co-NH3, four", (195.7, 195.9)), ("Co-NH3, opposite", (198.9,))), 2006152, 290),
    "[Ni(H2O)6]2+": ((("Ni-O", (203.9, 206.6)),), 2020185, None),
    "[Ni(NH3)6]2+": ((("Ni-N", (212.6,)),), 2010746, 173),
    "[Ni(en)3]2+": ((("Ni-N", (213.2,)),), 2300357, 293),
    "[Ti(H2O)6]3+": ((("Ti-O", (201.8, 204.7)),), 2003374, 240),
    "[Cr(H2O)6]3+": ((("Cr-O", (195.6,)),), 2102039, 296),
    "[Fe(H2O)6]3+": ((("Fe-O", (196.6, 201.4)),), 4343663, None),
    "[Fe(NCS)2(phen)2], high spin": ((("Fe-N", (208.3, 220.1, 221.6)),), 2300187, 15),
    "[Fe(NCS)2(phen)2], low spin": ((("Fe-N", (193.7, 198.0, 199.3)),), 2300188, 15),
    "CuSO4.5H2O, first site": ((("Cu-O, four", (196.9, 197.6)), ("Cu-O, two", (236.2,))), 7061270, 100),
    "CuSO4.5H2O, second site": ((("Cu-O, four", (193.6, 196.8)), ("Cu-O, two", (241.0,))), 7061270, 100),
    "[PtCl4]2-": ((("Pt-Cl", (230.8,)),), 2106926, None),
    "[Co(NH3)6]3+": ((("Co-N", (195.5, 195.9, 198.3)),), 2106540, None),                   # one of four cobalt atoms in the crystal
    "[PtCl6]2-": ((("Pt-Cl", (231.3,)),), 2105524, 293),
    "[Ni(CN)4]2-": ((("Ni-C", (185.9, 186.1)),), 1527717, None),
    "[CoCl4]2- in Cs3CoCl5": ((("Co-Cl", (226.8,)),), 2107224, None),
    "[Fe(CN)6]3-": ((("Fe-C", (192.9, 194.4)),), 1529925, None),
    "[Fe(CN)6]4-": ((("Fe-C", (191.6, 194.2)),), 4302110, 295),
    "Cr(CO)6": ((("Cr-C", (191.2, 192.0)), ("C-O", (114.0, 114.3))), 2204095, 11)}
# the six hydrates (NH4)2M(SO4)2.6H2O: M-O in pm and the record. Zinc is open
TUTTON = {"Mn": ((215.0, 220.0), 2310445), "Fe": ((208.7, 215.5), 2310448), "Co": ((206.4, 210.4), 2204139),
          "Ni": ((204.0, 206.7), 2009678), "Cu": ((196.6, 208.6, 220.0), 2019135)}
FLUORIDES = {"Cr": ((197.8, 201.2, 242.7), 9009095), "Mn": ((210.4, 213.1), 9007535), "Fe": ((199.8, 211.8), 9007536),
             "Co": ((201.5, 205.7), 2103614), "Ni": ((198.1, 202.1), 9007538), "Cu": ((190.7, 193.0, 230.5), 9009094),
             "Zn": ((201.9, 204.0), 2103615)}
# Chromium in three stones (Garcia-Lastra 2008, arXiv 0805.3186): colour, Cr-O in pm (+- 1), gap measured, computed for CrO6 alone, computed
# with the field of the other ions (all in cm^-1). For the spinel the two computed gaps are for 199.5 pm
STONES = {"ruby": ("red", (196.5,), 18070, 16043, 18179), "spinel": ("red", (198.0,), 18520, 15828, 19996),
          "emerald": ("green", (197.0, 197.5), 16130, 16188, 15739)}

# Table C: the gap in cm^-1. "table": Table 22.5 of the first page; "band": the first band in the table of the second page
GAP = {
    "[Ti(H2O)6]3+": (20300, "table"), "[V(H2O)6]3+": (18900, "table"), "[V(H2O)6]2+": (12600, "table"), "[CrCl6]3-": (13000, "table"),
    "[CrF6]3-": (16050, "band"), "emerald": (16260, "band"), "[Cr(H2O)6]3+": (17400, "table"), "[Cr(C2O4)3]3-": (17544, "band"),
    "[Cr(NH3)6]3+": (21500, "table"), "[Cr(en)3]3+": (21600, "band"), "[Cr(CN)6]3-": (26600, "table"), "Cr(CO)6": (34150, "table"),
    "[Cr(H2O)6]2+": (13900, "table"), "[Mn(H2O)6]2+": (8500, "table"), "[Mn(H2O)6]3+": (21000, "table"), "[Fe(H2O)6]2+": (10400, "table"),
    "[Fe(CN)6]4-": (32800, "table"), "[Fe(H2O)6]3+": (14300, "table"), "[Fe(CN)6]3-": (35000, "table"), "[Co(H2O)6]2+": (9300, "table"),
    "[CoF6]3-": (13000, "table"), "[Co(NH3)6]3+": (22900, "table"), "[Co(CN)6]3-": (34800, "table"), "[Ni(H2O)6]2+": (8500, "table"),
    "[Ni(NH3)6]2+": (10750, "band"), "[Ni(en)3]2+": (11200, "band"), "[Cu(H2O)6]2+": (12400, "d6re00168h"),
    "[Rh(NH3)6]3+": (34000, "table"), "[Ir(NH3)6]3+": (41000, "table"), "VCl4": (9010, "table"), "[CoCl4]2-": (3300, "table"),
    "[CoBr4]2-": (2900, "table"), "[CoI4]2-": (2700, "table")}
NICKEL_BANDS = {"H2O": (8500, 13800, 25300), "NH3": (10750, 17500, 28200), "en": (11200, 18350, 29000)}
CHROMIUM_BANDS = {"[Cr(H2O)6]3+": (17000, 24000), "emerald": (16260, 23700), "ruby": (17700, 25000)}
ORDER = ("I-", "Br-", "Cl-", "F-", "C2O4 2-", "H2O", "NH3", "en", "CN-", "CO")      # the ligands of this volume, from small to large gap

# Table D: International Critical Tables 6 (1929), pages 357 to 360. Salt: (molar mass for one metal, unpaired electrons, correction for the
# closed shells in 1e-6 cm^3/mol (an estimate), ((kelvin, specific susceptibility in 1e-6 cm^3/g), ...)). The table gives no temperature for the
# nitrate of chromium: 293 K is an assumption, and a caption says so
MAGNETS = {
    "(NH4)2Mn(SO4)2.6H2O": (391.22, 5, -200, ((14.9, 756), (20.4, 547), (77.4, 141.4), (169.2, 65.6), (289.8, 37.8))),
    "(NH4)2Fe(SO4)2.6H2O": (392.13, 4, -200, ((14.6, 547), (77.2, 121.6), (290.4, 32.6))),
    "(NH4)2Co(SO4)2.6H2O": (395.22, 3, -200, ((14.8, 322), (77.3, 78.4), (300.9, 24.6))),
    "(NH4)2Ni(SO4)2.6H2O": (394.98, 2, -200, ((14.6, 207.5), (77.2, 39.5), (169.6, 18.93), (286.6, 10.68))),
    "CuSO4.5H2O": (249.68, 1, -120, ((291, 5.9),)),
    "(NH4)Fe(SO4)2.12H2O": (482.18, 5, -240, ((14.8, 598), (290.2, 30.4))),
    "K3[Fe(CN)6]": (329.24, 1, -130, ((125, 14.43), (294, 7.08))),
    "Cr(NO3)3.9H2O": (400.15, 3, -160, ((293, 13.75),)),
    "Gd2(SO4)3.8H2O": (373.40, 7, -140, ((290, 72.9),))}
NONMAGNETIC = {"K4[Fe(CN)6].3H2O": -0.42, "[Co(NH3)6]Cl3": -0.38, "Fe(CO)5": -0.40, "K2[PtCl4]": -0.356}    # 1e-6 cm^3/g, no unpaired electron
MOMENTS = {"(NH4)2Mn(SO4)2.6H2O": (5.94, 5.91, 5.86, 5.92, 5.89), "(NH4)2Fe(SO4)2.6H2O": (5.01, 5.44, 5.49),
           "(NH4)2Co(SO4)2.6H2O": (3.88, 4.39, 4.89), "(NH4)2Ni(SO4)2.6H2O": (3.10, 3.12, 3.23, 3.18), "CuSO4.5H2O": (1.93,),
           "(NH4)Fe(SO4)2.12H2O": (5.84, 5.88), "K3[Fe(CN)6]": (2.21, 2.41), "Gd2(SO4)3.8H2O": (7.97,),
           "Cr(NO3)3.9H2O": (3.64,)}

# Table E: heats of formation in kJ/mol at 298.15 K (wagman1982): the ion in the gas and in water. V and Ti have no value in water
IONS = {"Ca": (1925.90, -542.83), "Cr": (2655.71, -143.5), "Mn": (2519.69, -220.75), "Fe": (2749.93, -89.1), "Co": (2844.20, -58.2),
        "Ni": (2931.39, -54.0), "Cu": (3054.07, 64.77), "Zn": (2782.78, -153.89)}
ELECTRONS = {"Ca": 0, "Cr": 4, "Mn": 5, "Fe": 6, "Co": 7, "Ni": 8, "Cu": 9, "Zn": 10}
HUMPS = {"Ca": 0, "Cr": 113, "Mn": 0, "Fe": 59, "Co": 84, "Ni": 127, "Cu": 92, "Zn": 0}                 # below the two lines, kJ/mol
STABILIZATION = {"Ca": 0, "Cr": 0.6, "Mn": 0, "Fe": 0.4, "Co": 0.8, "Ni": 1.2, "Cu": 0.6, "Zn": 0}      # in gaps, high spin, octahedron

# Table F: log beta at 25 °C (NIST SRD 46): {(metal, ligand, ionic strength): (log beta_1, log beta_2, ...)}. HEAT: kJ/mol for the last
BETA = {
    ("Ni", "NH3", 0): (2.72, 4.88, 6.54, 7.67, 8.33, 8.30), ("Ni", "NH3", 2): (2.85, 5.14, 6.92, 8.16, 8.96, 9.05),
    ("Ni", "en", 0): (7.32, 13.50, 17.61), ("Ni", "en", 1): (7.56, 13.95, 18.29), ("Cu", "NH3", 0): (4.02, 7.40, 10.2, 12.3),
    ("Cu", "en", 0): (10.50, 19.58), ("Cu", "en", 1): (10.80, 20.3), ("Zn", "NH3", 0): (2.21, 4.50, 6.86, 8.89),
    ("Zn", "en", 0): (5.66, 10.63)}
HEAT = {("Ni", "NH3", 2): (-102.5, -171.1), ("Ni", "en", 1): (-117.6, -44.8)}                           # kJ/mol and J/(K mol)
FIRST_EN = {"Mn": 2.74, "Fe": 4.26, "Co": 5.5, "Ni": 7.32, "Cu": 10.5, "Zn": 5.66}                      # I = 0, PHREEQC
EDTA = {"Mg": 10.57, "Ca": 12.42, "Mn": 15.6, "Fe(II)": 16.0, "Co": 18.17, "Ni": 20.1, "Cu": 20.5, "Zn": 18.0, "Al": 19.1, "Fe(III)": 27.7}
CU_NH3_FOURTH = 12.6                                                         # log beta_4 of copper with ammonia at I = 1; the first three are for I = 0
CYCLAM, OPEN_CHAIN = {"Ni": (22.2, -100.8), "Cu": (28.1, -135.6)}, {"Ni": (16.0, -70.7), "Cu": (23.2, -110.9)}
# log K and heat in kJ/mol, 2,3,2-tet at I = 1. For cyclam the strength lies between 0.1 and 1 and is to look up before a difference is taken
CROWN_HEAT, CRYPTAND_HEAT = {"K": -24.7}, {"K": -47.3}                       # kJ/mol
CROWN = {"Na": 0.80, "K": 2.06, "Rb": 1.56, "Cs": 0.95, "Ba": 3.81}                                     # 18-crown-6, I = 0
CRYPTAND = {"Na": 4.0, "K": 5.5, "Ba": 9.6}                                                             # [2.2.2], I = 0.1

# Table G: log K_1 of halides (NIST SRD 46), F, Cl, Br, I. STRENGTH has the ionic strength where it is not 1.0, CELSIUS the temperature where
# it is not 25
HALIDES = {
    "Al3+": (6.09, None, None, None), "Fe3+": (5.15, 0.63, -0.3, None), "In3+": (3.70, 2.20, 1.93, 0.99), "Cu2+": (0.9, -0.2, -0.64, None),
    "Zn2+": (0.6, -0.3, -0.50, -1.5), "Pb2+": (1.44, 0.90, 1.08, 1.4), "Bi3+": (None, 2.4, 2.22, 3.63), "Cd2+": (0.6, 1.35, 1.56, 1.89),
    "Ag+": (-0.32, 3.36, 4.3, 8.1), "Pd2+": (None, 4.47, 5.17, 6.08), "Hg2+": (1.03, 6.74, 9.07, 12.87)}
STRENGTH = {"In3+": (1, 1, 1, 2), "Zn2+": (1, 1, 2, 3), "Bi3+": (1, 1, 1, 0.5), "Ag+": (1, 1, 0.1, 4), "Hg2+": (0.5, 0.5, 0.5, 0.5)}
CELSIUS = {"In3+": (25, 20, 20, 25)}
MERCURY_HEAT = (4.2, -23.0, -42.3, -75.3)                                    # kJ/mol at I = 0.5; the first is less certain
ALUMINIUM_FLUORIDE = {"I": 0.1, "logK": 6.42, "heat": 4.6, "entropy": 138.5}

# Table H: exchange of one water at 298 K in 1/s (arXiv 2304.03381). For Cr2+ the number is a lower limit
EXCHANGE = {"Cu2+": 5.7e9, "Cr2+": 1.2e8, "Mn2+": 2.1e7, "Fe2+": 4.4e6, "Co2+": 3.2e6, "Ni2+": 3.2e4, "V3+": 5.0e2, "Fe3+": 1.6e2,
            "Cr3+": 2.4e-6}

# Table I: how many forms, with a form and its mirror image as two; in the second number as one: octahedron, prism, hexagon
FORMS = {"MA5B": ((1, 1), (1, 1), (1, 1)), "MA4B2": ((2, 2), (4, 3), (3, 3)), "MA4BC": ((2, 2), (5, 3), (3, 3)),
         "MA3B3": ((2, 2), (4, 3), (3, 3)), "MA2B2C2": ((6, 5), (18, 11), (11, 11)), "M(AA)2B2": ((3, 2), (5, 4), (2, 2)),
         "M(AA)3": ((2, 1), (2, 2), (1, 1)), "MABCDEF": ((30, 15), (120, 60), (60, 60))}


def moment(salt, k):
    """The moment in Bohr magnetons from the reading number k of a salt of Table D. 2.828 is a number for cgs units: chi in cm^3/mol, T in K."""
    mass, _, shells, readings = MAGNETS[salt]
    kelvin, chi = readings[k]
    return 2.828 * math.sqrt((chi * mass - shells) * 1e-6 * kelvin)


def spin_only(n):
    return math.sqrt(n * (n + 2))


def hydration(metal):
    """The heat of hydration of M2+ on the scale where H+ has zero, in kJ/mol."""
    gas, water = IONS[metal]
    return water - gas


def below_the_lines(metal):
    """How far the heat of hydration lies below the line from Ca to Mn or from Mn to Zn."""
    n = ELECTRONS[metal]
    a, b = ("Ca", "Mn") if n <= 5 else ("Mn", "Zn")
    na, nb = ELECTRONS[a], ELECTRONS[b]
    return hydration(a) + (hydration(b) - hydration(a)) * (n - na) / (nb - na) - hydration(metal)


def energy(log_constant, kelvin=T0):
    """The standard Gibbs energy of a decimal logarithm, in kJ/mol."""
    return -R * kelvin * math.log(10) * log_constant


def height(rate, kelvin=298.0):
    """The height of the hill for a rate constant in 1/s, in kJ/mol (Eyring)."""
    return R * kelvin * math.log(KB_H * kelvin / rate)


def nanometres(wavenumber):
    return 1e7 / wavenumber


def check():
    for salt, printed in MOMENTS.items():
        for k, value in enumerate(printed):
            assert abs(moment(salt, k) - value) <= 0.0051, (salt, k, moment(salt, k), value)
    for metal, value in HUMPS.items():
        assert abs(below_the_lines(metal) - value) < 0.6, (metal, below_the_lines(metal))
    for metal, value in {"Cr": 100, "Fe": 50, "Co": 89, "Ni": 122, "Cu": 89}.items():
        assert round(STABILIZATION[metal] * GAP[f"[{metal}(H2O)6]2+"][0] * KJ) == value, metal
    heights = {"Cu2+": 17, "Mn2+": 31, "Fe2+": 35, "Co2+": 36, "Ni2+": 47, "V3+": 58, "Fe3+": 60, "Cr3+": 105}
    assert {k: round(height(EXCHANGE[k])) for k in heights} == heights
    assert round(energy(BETA["Ni", "NH3", 0][-1]) - energy(BETA["Ni", "en", 0][-1])) == 53
    heat, entropy = HEAT["Ni", "en", 1]
    assert abs(energy(18.29) - (heat - T0 * entropy / 1000)) < 0.4
    heat, entropy = HEAT["Ni", "NH3", 2]
    assert abs(energy(9.05) - (heat - T0 * entropy / 1000)) < 0.4
    a = ALUMINIUM_FLUORIDE
    assert abs(energy(a["logK"]) - (a["heat"] - T0 * a["entropy"] / 1000)) < 0.1
    for row in (*STRENGTH.values(), *CELSIUS.values()):
        assert len(row) == 4
    assert round(energy(HALIDES["Hg2+"][3]) - energy(HALIDES["Hg2+"][1])) == -35
    assert round(GAP["[Ti(H2O)6]3+"][0] * KJ) == 243 and round(nanometres(20300)) == 493


if __name__ == "__main__":
    check()
    print("the numbers of I2: checked")
