"""The shared numbers of O3: Tables A to K of Section 3.2 of docs/plan/volumes/O3.md, with their sources and their states there.
A figure takes its number from here, so that a corrected value changes on every page. Correct a number here and in the plan in
the same pull request, and say from which source. A cell that the plan leaves empty is None here, and no page prints it.

    python figs/O3/_o3_numbers.py          fits all lines again and tests the numbers that the plan prints
"""

import math

R = 8.314462618e-3                       # kJ/(mol K)
KB, H, C = 1.380649e-23, 6.62607015e-34, 2.99792458e10     # J/K, J s, cm/s
ROOM = 298.15

# Table A: (sigma meta, sigma para). Roberts and Caserio 1977, Section 26.6; benzoic acids in water at 25 °C
SIGMA = {
    "O-": (-0.71, -1.00), "NH2": (-0.16, -0.66), "OH": (0.12, -0.37), "OCH3": (0.12, -0.27), "CH3": (-0.07, -0.17),
    "Si(CH3)3": (-0.04, -0.07), "C6H5": (0.06, -0.01), "F": (0.34, 0.06), "Cl": (0.37, 0.23), "CO2H": (0.36, 0.41),
    "COCH3": (0.38, 0.50), "CF3": (0.43, 0.54), "NO2": (0.71, 0.78), "N(CH3)3+": (0.88, 0.82), "H": (0.0, 0.0)}
# From other places, each with its own word in a caption. Br: a general article, its source not read. CN: from acids at 30 °C
SIGMA_OTHER = {"Br": (0.39, 0.23), "CN": (0.57, 0.62)}
# 10^5 Ka of the acids behind Table A, (meta, para)
ACIDS = {"H": (6.27, 6.27), "CH3": (5.35, 4.24), "OCH3": (8.17, 3.38), "F": (13.6, 7.22), "Cl": (14.8, 10.5), "NO2": (32.1, 37.0)}

# Table B: ethyl benzoates with OH- in 85 % ethanol at 30 °C, 10^5 k in L/(mol s), (meta, para); same source
ESTERS = {"H": (81.7, 81.7), "CH3": (57.7, 38.2), "OCH3": (None, 17.5), "F": (None, 251), "Cl": (605, 353), "NO2": (5180, 8480)}
ESTERS_ORTHO = {"CH3": 15.8, "F": 462, "Cl": 267, "NO2": 912}

# Table C: the same reaction elsewhere, k in L/(mol s). NBS Circular 510, Table 212.442, typed once by an AI agent. The keys are (place, guest)
IN_ETHANOL_25 = {("", "H"): 5.85e-4, ("m", "CH3"): 4.33e-4, ("p", "CH3"): 2.51e-4, ("p", "OCH3"): 1.15e-4, ("p", "NH2"): 1.27e-5,
                 ("m", "Cl"): 4.77e-3, ("p", "Br"): 2.89e-3}
IN_ACETONE_25 = {("", "H"): 2.87e-3, ("m", "CH3"): 1.71e-3, ("p", "CH3"): 1.16e-3, ("m", "NH2"): 1.65e-3, ("p", "NH2"): 8.40e-5,
                 ("p", "NO2"): 2.44e-1}
IN_ACID_100 = {("", "H"): 9.44e-5, ("p", "CH3"): 8.31e-5, ("p", "Cl"): 8.75e-5, ("p", "Br"): 8.64e-5, ("m", "NO2"): 8.64e-5}

# Table D: slopes of other reactions, same source as Table A
RHO = {"benzoic acids in water": 1.00, "phenylacetic acids": 0.49, "phenols": 2.11, "anilinium ions": 2.77,
       "ethyl benzoates with OH-": 2.43, "benzoic acids with methanol and acid": -0.23, "phenoxides with iodoethane": -0.99,
       "anilines with benzoyl chloride": -2.78, "benzyl chlorides with water": -2.18, "benzhydryl chlorides with ethanol": -5.09}

# Table E: benzyl chlorides in half acetone, half water, 1/s: water 60 °C, water 30 °C, 0.10 mol/L KOH 30 °C. Circular 510, Table 212.471
BENZYL = {("", "H"): (7.7e-6, 3.7e-7, 5.2e-6), ("m", "CH3"): (9.2e-6, 4.6e-7, 4.7e-6), ("p", "CH3"): (6.7e-5, 2.9e-6, 9.7e-6),
          ("m", "Br"): (1.55e-6, 6.5e-8, 2.8e-6), ("p", "Br"): (3.9e-6, 1.8e-7, 5.7e-6), ("m", "CN"): (1.03e-6, None, 5.5e-6),
          ("p", "CN"): (9.7e-7, None, 7.2e-6)}

# Table F: wavenumbers in 1/cm. The milestone uses the first pair, every other place the pair of O1
MILESTONE, PAIR_OF_O1 = (2900, 2100), (2900, 2130)

# Table H: Mayr's numbers at 20 °C, read in the database of the group of H. Mayr. Single values with the source; its licence was not seen
MAYR_E = {"diphenylmethyl": 5.47, "two p-methyl": 3.63, "two p-methoxy": 0.00, "two dihydrobenzofuran": -1.36,
          "two diphenylamino": -4.72, "two morpholino": -5.53}
MAYR_N = {"styrene": (0.78, 0.95, "CH2Cl2"), "(Z)-but-2-ene": (-2.44, 1.09, "CH2Cl2"), "methylenecyclopentane": (2.82, 0.90, "CH2Cl2"),
          "80 % ethanol": (6.68, 0.85, "the solvent, 1/s"), "chloride": (13.00, 0.60, "80 % ethanol"),
          "propan-1-amine": (13.33, 0.56, "water")}

# Table I: tert-butyl chloride at 25 °C: percent of ethanol by volume -> (k in 1/s from Circular 510, Y of 1956 from a general article)
SOLVENT = {100: (9.70e-8, -2.03), 90: (1.73e-6, -0.75), 80: (9.24e-6, 0.0), 70: (4.07e-5, 0.60), 60: (1.27e-4, 1.12),
           50: (3.67e-4, 1.66), 40: (1.29e-3, 2.20), 0: (3.3e-2, 3.49)}

# Table J: (pKa in water, pKa in DMSO, heat in the gas in kJ/mol with its error). None as error: the source gives none
THREE_PLACES = {"water": (14.0, 31.4, (1635, None)), "methanol": (15.5, 29.0, (1597, 8)), "ethanol": (15.9, 29.8, (1587, 4)),
                "tert-butanol": (19.2, 32.2, (1568, 4)), "phenol": (9.99, 18.0, (1462, 10)), "acetic acid": (4.76, 12.6, (1457, 6)),
                "benzoic acid": (4.20, 11.1, (1423, 9)), "toluene": (41, 43, (1600, 2))}

# Table K: strain in kJ/mol for the whole ring (wikipediaringstrain2026), the number of CH2, and the heat of burning of a free CH2
STRAIN = {3: 115.1, 4: 110.0, 5: 25.9, 6: 0.4, 7: 25.9, 8: 40.6}
FREE_CH2 = 658.6


def sigma(place, guest):
    """The constant of a guest: from Table A, or from the other places for Br and CN."""
    if guest == "H":
        return 0.0
    return (SIGMA.get(guest) or SIGMA_OTHER[guest])[0 if place == "m" else 1]


def sigma_from_acids(place, guest):
    return math.log10(ACIDS[guest][0 if place == "m" else 1] / ACIDS["H"][0])


def nine():
    """The nine esters of the milestone: (place, guest, sigma from the acids, 10^5 k)."""
    rows = [("", "H", 0.0, ESTERS["H"][0])]
    for g, pair in ESTERS.items():
        if g != "H":
            rows += [(p, g, sigma_from_acids(p, g), k) for p, k in zip("mp", pair) if k is not None]
    return rows


def fit(points):
    """Least squares: slope, its standard error, the value at 0, and R squared."""
    n = len(points)
    mx, my = sum(x for x, _ in points) / n, sum(y for _, y in points) / n
    sxx = sum((x - mx) ** 2 for x, _ in points)
    b = sum((x - mx) * (y - my) for x, y in points) / sxx
    a = my - b * mx
    rest = sum((y - a - b * x) ** 2 for x, y in points)
    return b, math.sqrt(rest / (n - 2) / sxx), a, 1 - rest / sum((y - my) ** 2 for _, y in points)


def isotope(heavy, light, kelvin=ROOM):
    """The isotope effect from two wavenumbers in 1/cm when only the zero-point energy counts: isotope(2100, 2900)."""
    return math.exp(H * C * (light - heavy) / (2 * KB * kelvin))


def ratio(difference, kelvin=ROOM):
    """The ratio of two rates, or of two amounts, for a difference of Gibbs energies in kJ/mol."""
    return math.exp(difference / (R * kelvin))


def height(k, kelvin=ROOM):
    """The Gibbs energy of activation in kJ/mol from a rate constant in 1/s (or in L/(mol s))."""
    return R * kelvin * math.log(KB * kelvin / (H * k))


def eyring(k1, t1, k2, t2):
    """Enthalpy in kJ/mol and entropy in J/(mol K) of activation from two constants."""
    dh = R * math.log((k2 / t2) / (k1 / t1)) / (1 / t1 - 1 / t2)
    return dh, 1000 * (dh - height(k1, t1)) / t1


def mayr(nucleophile, electrophile):
    """The rate constant of Table H at 20 °C, in L/(mol s) (in 1/s for a solvent)."""
    n, s, _ = MAYR_N[nucleophile]
    return 10 ** (s * (n + MAYR_E[electrophile]))


def ionising_power(percent):
    """Y of a mixture, from the constants of Table I."""
    return math.log10(SOLVENT[percent][0] / SOLVENT[80][0])


def half_life(k):
    return math.log(2) / k


def close(a, b, e):
    if abs(a - b) > e:
        raise AssertionError(f"computed {a:.5g}, and the plan has {b}")


def check():
    """The numbers that the plan prints, computed again."""
    rows = nine()
    assert len(rows) == 9
    b, e, _, r2 = fit([(s, math.log10(k)) for _, _, s, k in rows])
    close(b, 2.48, 0.005), close(e, 0.11, 0.005), close(r2, 0.985, 0.0005)
    close(fit([(sigma(p, g), math.log10(k)) for p, g, _, k in rows])[0], 2.47, 0.005)
    close(ESTERS["NO2"][1] / ESTERS["H"][1], 104, 0.5), close(ESTERS["NO2"][1] / ESTERS["OCH3"][1], 485, 0.5)
    for g, (m, p) in {"CH3": (-0.07, -0.17), "OCH3": (0.11, -0.27), "F": (0.34, 0.06), "Cl": (0.37, 0.22), "NO2": (0.71, 0.77)}.items():
        close(sigma_from_acids("m", g), m, 0.006), close(sigma_from_acids("p", g), p, 0.006)

    def line(d, out=()):
        return fit([(sigma(*k), math.log10(v)) for k, v in d.items() if v and k[1] not in out])

    b, e, *_ = line(IN_ACETONE_25)
    close(b, 2.40, 0.005), close(e, 0.07, 0.006)
    b, e, *_ = line(IN_ACETONE_25, ("NH2",))
    close(b, 2.48, 0.005), close(e, 0.05, 0.006)
    b, e, *_ = line(IN_ACID_100)
    close(b, 0.00, 0.01), close(e, 0.04, 0.006)
    close(IN_ACETONE_25["p", "NO2"] / IN_ACETONE_25["", "H"], 85, 0.5)
    b, e, *_ = line({k: v[0] for k, v in BENZYL.items()})
    close(b, -2.0, 0.05), close(e, 0.3, 0.05)
    b, e, *_ = line({k: v[0] for k, v in BENZYL.items() if k != ("p", "CH3")})
    close(b, -1.5, 0.05), close(e, 0.1, 0.05)
    b, e, *_ = line({k: v[1] for k, v in BENZYL.items()})
    close(b, -2.5, 0.05), close(e, 0.6, 0.05)
    close(isotope(2100, 2900), 6.89, 0.005), close(isotope(2130, 2900), 6.41, 0.005)
    for t, v in ((273.15, 8.22), (373.15, 4.68), (500, 3.16)):
        close(isotope(2100, 2900, t), v, 0.005)
    close(isotope(1350 / 1.35, 1350) / isotope(800 / 1.35, 800), 1.41, 0.005)
    for d, v in ((3, 3.35), (5.7, 10), (8, 25), (11.4, 99)):
        close(ratio(d), v, 0.5 if v > 20 else 0.05)
    for p, y in ((100, -1.98), (90, -0.73), (80, 0), (70, 0.64), (60, 1.14), (50, 1.60), (40, 2.14), (0, 3.55)):
        close(ionising_power(p), y, 0.006)
    close(SOLVENT[0][0] / SOLVENT[100][0], 340000, 500)
    for n, v in STRAIN.items():
        assert v / n < 39
    return True


if __name__ == "__main__":
    print("all numbers of the plan come out again" if check() else "")
