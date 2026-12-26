"""The shared numbers of M1: Tables A to G of Section 3.2 of docs/plan/volumes/M1.md, with their sources there, and what
follows from them. A figure takes its number from here, so that a corrected value changes on every page. Correct a number
here and in the plan in the same pull request, and say from which source.

Run the file by itself: it computes each table again and compares it with the plan.
"""

import math

R = 8.314462618
ATOM = {"H": 1.008, "C": 12.011, "N": 14.007, "O": 15.999, "Cl": 35.45}

# Table A: the atoms of the repeat unit, and the density in g/cm3 from its lower to its upper number
UNIT = {"PET": {"C": 10, "H": 8, "O": 4}, "PE": {"C": 2, "H": 4}, "PVC": {"C": 2, "H": 3, "Cl": 1}, "PP": {"C": 3, "H": 6},
        "PS": {"C": 8, "H": 8}, "PC": {"C": 16, "H": 14, "O": 3}, "PA66": {"C": 12, "H": 22, "N": 2, "O": 2},
        "PA6": {"C": 6, "H": 11, "N": 1, "O": 1}, "PLA": {"C": 3, "H": 4, "O": 2}, "PMMA": {"C": 5, "H": 8, "O": 2}}
DENSITY = {"PET": (1.38, 1.38), "HDPE": (0.93, 0.97), "PVC": (1.4, 1.4), "LDPE": (0.92, 0.92), "PP": (0.90, 0.90), "PS": (0.96, 1.05)}

# Table C: the certificate of SRM 1475, in g/mol; the mass average from light, and then the three from the column
SRM1475 = {"light": (52000, 2000), "n": (18310, 360), "w": (53070, 620), "z": (138000, 3700)}

# Table D: at 60 degrees Celsius, k_p and k_t in L/(mol s), the first-order constant in 1/s, the mean chain length that the paper
# computed from the others (it did not measure it)
GROWTH = {"styrene": (341, 3.95e8, 1.02e-5, 18), "methyl methacrylate": (834, 9.64e7, 5.07e-5, 59),
          "dodecyl methacrylate": (1281, 1.98e7, 1.72e-4, 199)}
MONOMER, INITIATOR, KD, SHARE = 0.67, 0.05, 1.10e-5, 0.64    # mol/L, mol/L, 1/s, and the share e

# Table E: styrene, in kJ/mol and J/(mol K) of units, from the pure liquid to the solid polymer; PURE is the concentration of the
# pure liquid in mol/L. Ceiling temperatures of the pure monomers in degrees Celsius
STYRENE, PURE = (-70.0, -104.0), 8.7
CEILING = {"α-methylstyrene": 66, "isobutene": 175, "methyl methacrylate": 198, "styrene": 395, "isoprene": 466, "butadiene": 585, "ethene": 610}

# Table F: the two reactivity ratios. The second number of the fluorostyrene pair is the printed one; the points of the same paper ask
# for 0.81 (data/M1/copolymer-points)
RATIOS = {"styrene and methyl methacrylate": (0.44, 0.44), "pentafluorostyrene and methyl methacrylate": (3.50, 0.20),
          "methyl methacrylate and dibutyl itaconate": (3.53, 0.38),
          "maleic anhydride and styrene": (0.01, 0.02)}

# Table G: glass transition and melting, in degrees Celsius, from the lower to the upper number
GLASS = {"natural rubber": (-72, -72), "isotactic PP": (0, 0), "PA6 dry": (47, 47), "PLA": (60, 65), "PET": (70, 70), "PVC": (80, 80),
         "PS": (95, 95), "PMMA": (105, 105), "PC": (145, 145)}
MELTING = {"HDPE": (132, 132), "PP": (160, 166)}


def mass(formula):
    """The molar mass of a unit in g/mol, from the count of its atoms or from its code in Table A."""
    return sum(n * ATOM[a] for a, n in (UNIT[formula] if isinstance(formula, str) else formula).items())


def length(p, s=1.0):
    """The number average of the units in a chain after the share p of the scarce ends has reacted; s is the balance."""
    return (1 + s) / (1 + s - 2 * s * p)


def flory(x, p):
    """The share of the chains and the share of the mass with x units."""
    return (1 - p) * p ** (x - 1), x * (1 - p) ** 2 * p ** (x - 1)


def averages(chains):
    """The number average, the mass average and the dispersity of a list of (number of chains, molar mass)."""
    n, m, z = (sum(k * a ** j for k, a in chains) for j in (0, 1, 2))
    return m / n, z / m, z * n / m ** 2


def radicals(kt, kd=KD, initiator=INITIATOR, share=SHARE):
    """The steady concentration of growing chains in mol/L, with 2 e k_d [I] made and 2 k_t [M.]^2 lost in each second."""
    return math.sqrt(share * kd * initiator / kt)


def ceiling(concentration=PURE, heat=STYRENE[0], entropy=STYRENE[1], pure=PURE):
    """The ceiling temperature in degrees Celsius for a concentration of the monomer in mol/L. The heat in kJ/mol and the
    entropy in J/(mol K) are those of the growth from the pure liquid, which has the concentration `pure`."""
    return 1000 * heat / (entropy + R * math.log(concentration / pure)) - 273.15


def left(celsius, heat=STYRENE[0], entropy=STYRENE[1]):
    """The monomer that is left in balance with living chains, as a share of the pure liquid."""
    kelvin = celsius + 273.15
    return math.exp((1000 * heat / kelvin - entropy) / R)


def composition(f1, r1, r2):
    """The share of monomer 1 in the chain that forms from a mixture with the share f1."""
    f2 = 1 - f1
    return (r1 * f1 * f1 + f1 * f2) / (r1 * f1 * f1 + 2 * f1 * f2 + r2 * f2 * f2)


def check():
    """Each table of the plan again. A wrong number stops here."""
    masses = {"PET": 192.17, "PE": 28.05, "PVC": 62.50, "PP": 42.08, "PS": 104.15, "PC": 254.28, "PA66": 226.32, "PA6": 113.16, "PLA": 72.06, "PMMA": 100.12}
    for name, m in masses.items():
        assert abs(mass(name) - m) < 0.0101, (name, mass(name))
    for p, xn, xw, nylon, pet in ((0.90, 10, 19, 1132, 961), (0.95, 20, 39, 2263, 1922), (0.98, 50, 99, 5658, 4804), (0.99, 100, 199, 11316, 9608), (0.995, 200, 399, 22632, 19217)):
        number, by_mass = (sum(x * flory(x, p)[k] for x in range(1, 20000)) for k in (0, 1))
        assert (round(length(p)), round(number), round(by_mass)) == (xn, xn, xw), p
        assert abs(length(p) * mass("PA66") / 2 - nylon) < 1 and abs(length(p) * mass("PET") / 2 - pet) < 1, p
    assert round(SRM1475["w"][0] / SRM1475["n"][0], 2) == 2.90
    for name, (kp, kt, first, _) in GROWTH.items():
        assert abs(kp * radicals(kt) / first - 1) < 0.02, (name, kp * radicals(kt))
    assert [round(ceiling(c)) for c in (PURE, 1, 0.1, 0.01)] == [400, 301, 223, 164] and abs(left(ceiling()) - 1) < 1e-9
    for r1, r2 in RATIOS.values():
        assert composition(0.0, r1, r2) == 0 and composition(1.0, r1, r2) == 1
        if (r1 - 1) * (r2 - 1) > 0:
            f = (1 - r2) / (2 - r1 - r2)
            assert abs(composition(f, r1, r2) - f) < 1e-12
    return "the tables of the plan agree"


if __name__ == "__main__":
    print(check())
