"""Shared by the figures of Chapter 3 of O3 (Conformation and Hyperconjugation): the measured numbers and the sums of the chapter.

Energies are in kJ/mol, lengths in angstroms, angles in degrees. A turn of 0 means that the two ends hide each other. The
barriers and the shapes stand with their sources in data/O3/turn-barriers, the curves of ethane and butane in data/O1/turning-curves.

    python figs/O3/_o3_03.py          tests every number that the chapter prints
"""

import csv
import math
import os

import numpy as np
from _o3_numbers import KB, ROOM, C, H, R

CAL = 4.184
AVOGADRO = 6.02214076e23
BARRIER = 12.5                                       # the round number of the chapter, as in O1
CURVE = 12.25                                        # the height of the curve in the database
# name -> (barrier, pairs of bonds in line on top, closest ends in the gap form, the same on top of a stiff turn, twice the usual radius)
TESTS = {"methanol": (4.46, 1, 2.323, 2.113, 2.40), "methylamine": (8.27, 2, None, None, 2.40), "ethane": (12.25, 3, 2.529, 2.315, 2.40),
         "1,1,1-trifluoroethane": (13.60, 3, 2.657, 2.411, 2.67), "hexafluoroethane": (16.57, 3, 2.740, 2.441, 2.94),
         "1,1,1-trichloroethane": (23.01, 3, 2.915, 2.606, 2.95)}
ETHANE = (1.536, 1.091, 108.0)                       # C-C, C-H, angle H-C-H: Herzberg 1966
RADIUS, SMALL_RADIUS = 1.20, 1.09                    # the usual radius of hydrogen, and a newer one
# the parts of the energy of ethane, on top minus gap, means of about a dozen computations (Schwarz, Frenking and Pan 2025, Table 1)
STIFF = {"total": 12.5, "motion": 25.5, "pull": -69, "electrons push": 34, "nuclei push": 22}
RELAXED = {"total": 12, "motion": -12, "pull": 864, "electrons push": -400, "nuclei push": -440}
LOAN_GAP, LOAN_TOP = 2.56 * CAL, 0.99 * CAL          # one loan from C-H to the empty partner of C-H (Weinhold 2023)
MODEL = {"A": (-8.0, 20.5), "B": (9.0, 3.5), "C": (3.0, 9.5)}      # invented parts of 12.5: the loan first, the push first, a third path
BUTANE = {1: 242, 2: 43, 3: 1146, 4: 40, 5: -6, 6: -36}            # terms of the measured curve, per cm
GAUCHE = 3.8                                         # the price of the crowded form of butane in O1
HERE = os.path.dirname(os.path.abspath(__file__))


def factor(energy, kelvin=ROOM):
    return math.exp(-energy / (R * kelvin))


def speed(energy, kelvin=ROOM):
    """Passages over a hill in one second."""
    return KB * kelvin / H * factor(energy, kelvin)


def height(degrees, top=BARRIER):
    """The energy of ethane against the turn."""
    return top / 2 * (1 + np.cos(np.radians(3 * np.asarray(degrees, float))))


def butane(degrees):
    a = np.radians(180 - np.asarray(degrees, float))
    return 0.01196266 * sum(t / 2 * (1 - np.cos(n * a)) for n, t in BUTANE.items())


def share(low, high, curve=height, kelvin=ROOM):
    """The share of the molecules with a turn between two angles, for a curve of energy against the turn."""
    t = np.linspace(0, 360, 36001)
    w = np.exp(-curve(t) / (R * kelvin))
    return float(w[(t >= low) & (t < high)].sum() / w[:-1].sum())


def two_forms(gap, kelvin=ROOM):
    """The share of the one low form beside two equal forms that lie higher by gap."""
    return 1 / (1 + 2 * factor(gap, kelvin))


def distances(turn, shape=ETHANE):
    """The nine distances between the hydrogens of the two ends of ethane."""
    cc, ch, hch = shape
    a = math.asin(math.sin(math.radians(hch / 2)) * 2 / math.sqrt(3))        # the angle between a C-H bond and the line C-C
    r, z = ch * math.sin(a), cc / 2 + ch * math.cos(a)
    return sorted(math.sqrt(4 * z * z + 2 * r * r * (1 - math.cos(math.radians(turn + 120 * i - 120 * j)))) for i in range(3) for j in range(3))


def entropy(barrier, kelvin=184.1):
    """The entropy of ethane gas in J/(K mol) for a barrier in kJ/mol, with the levels of a hindered turn."""
    c, k = C, KB * kelvin
    mass = 30.070e-3 / AVOGADRO
    moments = (10.4811e-47, 42.2486e-47, 42.2486e-47)
    flight = 2.5 + math.log((2 * math.pi * mass * k / H ** 2) ** 1.5 * k / 101325)
    spin = 1.5 + 0.5 * math.log(math.pi * math.prod(moments) * (8 * math.pi ** 2 * k / H ** 2) ** 3)
    shake = 0.0
    for w in [2954, 1388, 995, 2896, 1379] + [2969, 1468, 1190, 2985, 1469, 822] * 2:
        x = H * c * w / k
        shake += x / math.expm1(x) - math.log1p(-math.exp(-x))
    e = levels(barrier)
    b = np.exp(-e * H * c / k)
    turn = math.log(b.sum()) + (e * b).sum() / b.sum() * H * c / k
    return 1000 * R * (flight + spin + shake + turn - math.log(18))


def levels(barrier):
    """The levels of the turn of ethane, per cm, counted from the lowest."""
    b = H / (8 * math.pi ** 2 * C * 2.6203e-47)
    top = barrier * 1000 / AVOGADRO / H / C
    n = np.arange(-60, 61)
    m = np.diag(b * n ** 2 + top / 2.0)
    for i in range(len(n) - 3):
        m[i, i + 3] = m[i + 3, i] = -top / 4
    e = np.linalg.eigvalsh(m)
    return e - e[0]


def computed(name):
    """The rows of our own computation: turn or corners."""
    with open(os.path.join(HERE, "..", "..", "data", "O3", "turn-barriers", "computed", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def reported(molecule):
    """The barriers in the literature until 1973: (year, sign, kJ/mol, error, name, kind)."""
    with open(os.path.join(HERE, "..", "..", "data", "O3", "turn-barriers", "extract", "reported.csv"), newline="", encoding="utf-8") as f:
        return [(int(r["year"]), r["sign"], CAL * float(r["barrier_kcal_mol"]), CAL * float(r["error_kcal_mol"] or 0), r["investigator"], r["kind"])
                for r in csv.DictReader(f) if r["molecule"] == molecule]


if __name__ == "__main__":
    print(f"factor {factor(BARRIER):.5f}, with the curve {factor(CURVE):.5f}")
    for t in (100, 200, 250, ROOM, 400):
        print(f"  {t} K: {speed(BARRIER, t):.3g} a second, one in {1 / speed(BARRIER, t):.3g} s; factor {factor(BARRIER, t):.3g}")
    print("speed with 12.25", f"{speed(12.25):.3g}", "with 13.8 (propane)", f"{speed(13.8):.3g}")
    for w in (10, 20, 30):
        print(f"share within {w} degrees of a gap {3 * share(60 - w, 60 + w):.3f}; within {w} of the top {1 - 3 * share(w, 120 - w):.4f}")
    print("within 5 of the top", round(1 - 3 * share(5, 115), 5))
    print("for each pair", {n: round(v[0] / v[1], 2) for n, v in TESTS.items()}, BARRIER / 3)
    print("overlap on top", {n: round(v[4] - v[3], 2) for n, v in TESTS.items() if v[3]}, "in the gap form",
          {n: round(v[4] - v[2], 2) for n, v in TESTS.items() if v[3]})
    print("H to H", [round(x, 3) for x in distances(60)], [round(x, 3) for x in distances(0)])
    print("angle to the line", 180 - math.degrees(math.asin(math.sin(math.radians(54)) * 2 / math.sqrt(3))))
    print("reaches 2.40 at", min(t for t in np.arange(0, 60, 0.1) if distances(t)[0] >= 2.40))
    print("stiff", sum(v for k, v in STIFF.items() if k != "total"), "relaxed", sum(v for k, v in RELAXED.items() if k != "total"))
    print("one loan", round(LOAN_GAP, 1), round(LOAN_TOP, 1), "six", round(6 * LOAN_GAP, 1), round(6 * LOAN_TOP, 1), round(6 * (LOAN_GAP - LOAN_TOP), 1))
    print("model", {k: sum(v) for k, v in MODEL.items()})
    for t in (0, 60, 65, 120, 180):
        print("butane", t, round(float(butane(t)), 2))
    print("butane shares", [(t, round(two_forms(GAUCHE, t), 3)) for t in (150, 200, 250, ROOM, 400, 600)])
    print("butane by the curve, anti", round(share(120, 240, butane), 3), round(share(120, 240, butane, 200), 3), round(share(120, 240, butane, 400), 3))
    print("half gauche with 3.8 at", GAUCHE / (R * math.log(2)), "and 2.83:", 2.83 / (R * math.log(2)))
    for v in (0, 4.184, 8.368, CURVE, 12.38, 16.736):
        print(f"entropy at 184.1 K for a barrier of {v}: {entropy(v):.1f}", [round(float(x)) for x in levels(v)[:4]])
    print("measured", round(49.57 * CAL, 1), round(0.15 * CAL, 1))
    print("propane", [(y, round(v, 1)) for y, s, v, e, n, k in reported("propane")], "mean",
          round(np.mean([v for y, s, v, e, n, k in reported("propane") if not s and k == "reported"]), 1))
    print("ethane", [(y, s, round(v, 1), round(e, 1), n, k) for y, s, v, e, n, k in reported("ethane")])
