"""Shared by the figures of Chapter 2 of O3 (Bond Energies and Strain): the measured heats and the sums of the chapter.

All heats of formation are for the gas at 298 K in kJ/mol, from the NIST Chemistry WebBook, and stand with their errors and
authors in data/O3/ring-heats. The group values are those of S. W. Benson and H. E. O'Neal (1970), Table A-1.

    python figs/O3/_o3_02.py          tests every number that the chapter prints
"""

import math

from _o3_numbers import FREE_CH2, KB, H, R, fit, height

CAL = 4.184
CH2_STEP = -20.7                                     # the reference of the chapter for one CH2, kJ/mol
# open chains: name -> (number of CH2, heat, error)
CHAINS = {"ethane": (0, -84.0, 0.4), "propane": (1, -104.7, 0.5), "butane": (2, -125.6, 0.67), "pentane": (3, -146.8, 0.59),
          "hexane": (4, -167.2, 0.79), "heptane": (5, -187.8, 0.79), "octane": (6, -208.4, 0.67), "decane": (8, -249.7, 1.1)}
# rings of CH2 groups; four, seven and nine are the liquid and the vaporization
RINGS = {3: 53.3, 4: 26.6, 5: -76.4, 6: -123.1, 7: -117.9, 8: -126.1, 9: -133.0}
RING_NAMES = {3: "cyclopropane", 4: "cyclobutane", 5: "cyclopentane", 6: "cyclohexane", 7: "cycloheptane", 8: "cyclooctane"}
# group values, kcal/mol in the source
CH3, CH2, CH, C, GAUCHE = (CAL * v for v in (-10.08, -4.95, -1.90, 0.50, 0.80))
# branched alkanes: name -> (CH3, CH2, CH, C, crowded neighbours, measured heat)
ALKANES = {"ethane": (2, 0, 0, 0, 0, -84.0), "propane": (2, 1, 0, 0, 0, -104.7), "butane": (2, 2, 0, 0, 0, -125.6),
           "pentane": (2, 3, 0, 0, 0, -146.8),
           "2-methylpropane": (3, 0, 1, 0, 0, -134.2), "2-methylbutane": (3, 1, 1, 0, 1, -153.7),
           "2-methylpentane": (3, 2, 1, 0, 1, -174.3), "2-methylhexane": (3, 3, 1, 0, 1, -195.0),
           "2,2-dimethylpropane": (4, 0, 0, 1, 0, -167.9), "2,2-dimethylbutane": (4, 1, 0, 1, 2, -185.6),
           "2,2-dimethylpentane": (4, 2, 0, 1, 2, -206.2), "2,2-dimethylhexane": (4, 3, 0, 1, 2, -224.7),
           "2,3-dimethylbutane": (4, 0, 2, 0, 2, -177.8), "2,2,3,3-tetramethylbutane": (6, 0, 0, 2, 6, -225.9)}
# methane loses its hydrogen atoms one by one
ATOM_H, ATOM_C = 217.998, 716.68
PIECES = [-74.6, 145.69, 386.39, 594.13, ATOM_C]     # CH4, CH3, CH2, CH, C
# the first C-H bond: name -> (molecule, radical)
FIRST = {"methane": (-74.6, 147.0), "ethane": (-84.0, 119.0), "propane": (-104.7, 90.0), "2-methylpropane": (-134.2, 48.0),
         "toluene": (50.1, 207.0), "benzene": (82.9, 339.0)}
# Benson and O'Neal: name -> (CH2, CH, C, heat of formation, energy of activation of the opening in the gas), kcal/mol in the source
HILLS = {"cyclopropane": (3, 0, 0, 12.7, 65.5), "cyclobutane": (4, 0, 0, 6.3, 62.5), "spiropentane": (4, 0, 1, 44.2, 55.5),
         "bicyclo[2.1.0]pentane": (3, 2, 0, 36.0, 45.6), "bicyclo[2.2.0]hexane": (4, 2, 0, 29.6, 36.0),
         "bicyclo[3.1.0]hexane": (4, 2, 0, 10.3, 57.4), "bicyclo[2.1.1]hexane": (4, 2, 0, 15.4, 55.0)}
FUSED = {"bicyclo[3.1.0]hexane": (4, 2, 0, 39.0), "bicyclo[4.1.0]heptane": (5, 2, 0, 2.0), "spiropentane": (4, 0, 1, 185.1),
         "bicyclo[1.1.0]butane": (2, 2, 0, 217.0), "bicyclo[2.1.0]pentane": (3, 2, 0, 158.0), "norbornane": (5, 2, 0, -54.9),
         "trans-decalin": (8, 2, 0, -182.2)}


def strain(n, step=CH2_STEP):
    """The strain of a ring of n CH2 groups against the reference step."""
    return RINGS[n] - n * step


def bill(name, crowd=True):
    """The heat of formation of an alkane from its groups."""
    p, s, t, q, g, _ = ALKANES[name]
    return p * CH3 + s * CH2 + t * CH + q * C + (g * GAUCHE if crowd else 0)


def fused(name):
    s, t, q, h = FUSED[name]
    return h - s * CH2 - t * CH - q * C


def hill(name):
    """The strain of a ring and the energy of activation of its opening, both from the report, in kJ/mol."""
    s, t, q, heat, e = HILLS[name]
    return CAL * heat - s * CH2 - t * CH - q * C, CAL * e


def steps():
    """The four steps of methane, from the first hydrogen to the last."""
    return [b + ATOM_H - a for a, b in zip(PIECES, PIECES[1:])]


def first(name):
    m, r = FIRST[name]
    return r + ATOM_H - m


def share_of_s(degrees):
    """The share of s in two equal hybrids of one atom that open by this angle."""
    c = math.cos(math.radians(degrees))
    return c / (c - 1)


if __name__ == "__main__":
    print("steps of methane", [round(x, 1) for x in steps()], "sum", round(sum(steps()), 1), "mean", round(sum(steps()) / 4, 1))
    print("first bonds", {n: round(first(n), 1) for n in FIRST})
    b, e, a, r2 = fit([(n, h) for n, h, _ in CHAINS.values()])
    print(f"step {b:.2f} +- {e:.2f}, start {a:.2f}, R2 {r2:.6f}", "rest", [round(h - a - b * n, 2) for n, h, _ in CHAINS.values()])
    for k in (4, 5):
        s = fit([(n, h) for n, h, _ in list(CHAINS.values())[:k]])
        print("first", k, "chains", round(s[0], 2), round(s[1], 2), [round(strain(n, s[0]), 1) for n in RINGS])
    print("groups", [round(x, 2) for x in (CH3, CH2, CH, C, GAUCHE)])
    for n in ALKANES:
        print(f"  {n:28s} {bill(n):8.1f} {bill(n, False):8.1f} {ALKANES[n][5]:8.1f} {ALKANES[n][5] - bill(n):6.1f}")
    for step in (CH2_STEP, RINGS[6] / 6, -20.9):
        print(f"step {step:.2f}", [round(strain(n, step), 1) for n in RINGS], [round(strain(n, step) / n, 1) for n in RINGS])
    print("burning", round(2091.4 / 3, 1), round(2091.4 - 3 * FREE_CH2, 1), round(393.51 + 285.83 + CH2_STEP, 1))
    print("hills", {n: [round(x, 1) for x in hill(n)] for n in HILLS})
    print("fused", {n: round(fused(n), 1) for n in FUSED})
    k = math.log(2) / 300
    print("clock", k, height(k, 387.15), "k at 298", KB * 298.15 / H * math.exp(-height(k, 387.15) / (R * 298.15)))
    print("s", [round(share_of_s(x), 3) for x in (104, 114.5, 109.4712, 120)], 2 * (share_of_s(104) + share_of_s(114.5)))
    print("angle of sp5", math.degrees(math.acos(-1 / 5)))
