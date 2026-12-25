"""Shared by the figures of Chapter 3 of O3 (Conformation and Hyperconjugation): the measured numbers and the sums of the chapter.

Energies are in kJ/mol, lengths in angstroms, angles in degrees. A turn of 0 means that the two ends hide each other. The
barriers and the shapes stand with their sources in data/O3/turn-barriers, our own computation in data/O3/ethane-turned, the curves of ethane and butane in data/O1/turning-curves.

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
MODEL = {"A": (64, 56), "B": (30, 39), "C": (45, 48)}              # invented: the ethane without loans above the real gap form, in the gap form and on top
BUTANE = {1: 242, 2: 43, 3: 1146, 4: 40, 5: -6, 6: -36}            # terms of the measured curve, per cm
GAUCHE = 3.8                                         # the price of the crowded form of butane in O1
TOWER = (10.5, 5.5)                                  # the lab: the height between the two clay forks, and the reach of a tooth, in cm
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


def table(name):
    """The rows of our own computation: turn, corners or overlap."""
    with open(os.path.join(HERE, "..", "..", "data", "O3", "ethane-turned", "extract", name + ".csv"), newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def parts(rule):
    """The two parts of the hill by a rule: the push (the change of the ethane without loans) and the loan that is lost on top."""
    gap, top = MODEL[rule] if isinstance(rule, str) else rule
    return top - gap, gap - (top - BARRIER)


def lending(angle, column="full_with_empty"):
    """The overlap of two model orbitals at the two ends of ethane against the angle between their bonds, from the table."""
    rows = table("overlap")
    a = abs((np.asarray(angle, float) + 180) % 360 - 180)
    return np.interp(a, [float(r["angle_deg"]) for r in rows], [float(r[column]) for r in rows])


def squares(turn, column):
    """The squares of the overlaps of all nine pairs of bonds, added up. For a loan each pair counts both ways."""
    return float((2 if column == "full_with_empty" else 1) * sum(lending(turn + 120 * k, column) ** 2 for k in range(3)) * 3)


def tower(turn):
    """The shortest distance between a tooth of the upper clay fork and one of the lower, in cm."""
    high, reach = TOWER
    a = math.radians((turn + 60) % 120 - 60)
    return math.sqrt(high ** 2 + 2 * reach ** 2 * (1 - math.cos(a)))


def dots(barrier, n, seed, kelvin=ROOM):
    """n turns between 0 and 360 with the shares of a hill of this height, always the same ones for a seed."""
    rng = np.random.default_rng(seed)
    out = []
    while len(out) < n:
        t = rng.uniform(0, 360)
        if rng.uniform() < math.exp(-float(height(t, barrier)) / (R * kelvin)):
            out.append(t)
    return np.array(out)


def reported(molecule):
    """The barriers in the literature until 1973: (year, sign, kJ/mol, error, name, kind)."""
    out = []
    folder = os.path.join(HERE, "..", "..", "data", "O3", "turn-barriers", "extract")
    with open(os.path.join(folder, "reported.csv"), newline="", encoding="utf-8") as f, open(os.path.join(folder, "kinds.csv"), newline="", encoding="utf-8") as g:
        for r, k in zip(csv.DictReader(f), csv.DictReader(g)):
            if r["molecule"] == molecule:
                out.append((int(r["year"]), r["sign"], CAL * float(r["barrier_kcal_mol"]), CAL * float(r["error_kcal_mol"] or 0), r["investigator"], k["kind"]))
    return out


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
    print("model", {k: (parts(k), sum(parts(k))) for k in MODEL})
    for k in ("full_with_full", "full_with_empty"):
        print(k, "gap", round(squares(60, k), 5), "top", round(squares(0, k), 5), "ratio", round(100 * squares(0, k) / squares(60, k)))
    print("tower", [round(tower(t), 2) for t in (0, 30, 60)], round(100 - 100 * tower(0) / tower(60), 1),
          "ethane", round(100 - 100 * distances(0)[0] / distances(60)[0], 1))
    print("within 30 of a top", {v: round(1 - 3 * share(30, 90, lambda t, v=v: height(t, v)), 3) for v in (0, 4.5, 12.5)})
    print("hills whose entropy is in the band", [v for v in range(0, 21) if abs(entropy(v) - 49.57 * CAL) <= 0.15 * CAL])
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
