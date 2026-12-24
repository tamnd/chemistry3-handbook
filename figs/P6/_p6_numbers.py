"""The shared numbers of P6 (docs/plan/volumes/P6.md, section 3.2): Tables A, B, D and H are computed here from the
constants, and an `assert` compares each with the plan. A chapter takes its numbers from this file.
"""

import csv
import itertools
import math
from collections import Counter
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[2]

K_B, H, N_A = 1.380649e-23, 6.62607015e-34, 6.02214076e23      # J/K, J s, 1/mol
C_CM, E_CHARGE = 2.99792458e10, 1.602176634e-19                # cm/s, C
DALTON, R = 1.66053906892e-27, K_B * N_A                       # kg, J/(mol K)
KELVIN_CM = H * C_CM / K_B                                     # K for one wave number

# ------------------------------------------------------------------------------------------ table A, the size of kT
assert round(KELVIN_CM, 4) == 1.4388
for _t, _row in ((298.15, (2.479, 207.2, 25.7, 4.116)), (300.0, (2.494, 208.5, 25.85, 4.142))):
    assert (round(R * _t / 1000, 3), round(_t / KELVIN_CM, 1), round(K_B * _t * 1e21, 3)) == (_row[0], _row[1], _row[3])
    assert abs(1000 * K_B * _t / E_CHARGE - _row[2]) < 0.01


# ------------------------------------------------------------------------------------------ table B, the five sums
def two_states(x):
    """The sum, the energy in steps, and the heat capacity in k. x is the step divided by kT."""
    return 1 + math.exp(-x), 1 / (math.exp(x) + 1), x * x * math.exp(-x) / (1 + math.exp(-x)) ** 2


def equal_steps(x):
    """The same three for a ladder with equal steps."""
    return 1 / (1 - math.exp(-x)), 1 / (math.exp(x) - 1), x * x * math.exp(-x) / (1 - math.exp(-x)) ** 2


def turning(t, last=400):
    """The sum of a turning pair with two unequal ends. t is the temperature divided by its characteristic temperature."""
    return sum((2 * j + 1) * math.exp(-j * (j + 1) / t) for j in range(last))


def weighted(energies, x):
    """The mean and the variance of the energy of a list of states, in steps."""
    w = [math.exp(-x * e) for e in energies]
    mean = sum(a * e for a, e in zip(w, energies)) / sum(w)
    return mean, sum(a * e * e for a, e in zip(w, energies)) / sum(w) - mean**2


for _x in (0.5, 1.0, 3.0):
    for _sum, _levels in ((two_states, range(2)), (equal_steps, range(400))):
        _mean, _var = weighted(_levels, _x)
        assert abs(_sum(_x)[1] - _mean) < 1e-9 and abs(_sum(_x)[2] - _x * _x * _var) < 1e-9
assert abs(turning(100) / 100 - 1) < 0.01


# ------------------------------------------------------------------------------------------ table D, the molecules
def thermal_wavelength(mass, t=298.15):
    """In metres, for the mass of one molecule in daltons."""
    return H / math.sqrt(2 * math.pi * mass * DALTON * K_B * t)


def entropy_of_translation(mass, t=298.15, p=1e5):
    """In J/(K mol), for a gas of one kind of molecule at the pressure p in pascals."""
    return R * (math.log(K_B * t / p / thermal_wavelength(mass, t) ** 3) + 2.5)


def _rows(name):
    path = ROOT / "data" / "Q1" / "diatomic-constants" / "extract" / name
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


# HD, HI and Cl2 are not in the data set, and it has no constant of rotation for O2. These numbers are from the same kind of
# page of the NIST Chemistry WebBook, "Constants of diatomic molecules": we, wexe, Be and alphae in 1/cm.
CONSTANTS = {r["formula"]: tuple(float(r[k] or 0) for k in ("we", "wexe", "be", "alphae")) for r in _rows("constants.csv")}
CONSTANTS |= {"HD": (3813.15, 91.65, 45.655, 1.986), "HI": (2309.014, 39.6435, 6.5111, 0.16886),
              "Cl2": (559.72, 2.675, 0.24399, 0.00149), "O2": CONSTANTS["O2"][:2] + (1.44563, CONSTANTS["O2"][3])}

# A measured entropy belongs to the natural mixture of the isotopes, so the masses are the atomic weights of elements.yaml.
# Only H and D have the masses of the single atoms, because Chapters 6 and 7 compare them.
_ELEMENTS = yaml.safe_load((ROOT / "elements.yaml").read_text(encoding="utf-8"))
_ELEMENTS = _ELEMENTS["elements"] if isinstance(_ELEMENTS, dict) else _ELEMENTS
MASS = {e["symbol"]: float(e["weight"]["abridged"]) for e in _ELEMENTS if "abridged" in (e.get("weight") or {})}       # daltons
MASS |= {r["atom"]: float(r["mass_u"]) for r in _rows("masses.csv") if r["atom"] in ("H", "D")}
PAIR = {"H2": ("H", "H"), "HD": ("H", "D"), "D2": ("D", "D"), "N2": ("N", "N"), "CO": ("C", "O"), "O2": ("O", "O"),
        "HI": ("H", "I"), "Cl2": ("Cl", "Cl"), "I2": ("I", "I")}
SYMMETRY = {f: 2 if a == b else 1 for f, (a, b) in PAIR.items()}
WEIGHT = {f: MASS[a] + MASS[b] for f, (a, b) in PAIR.items()}                                   # daltons
THETA_V = {f: KELVIN_CM * (CONSTANTS[f][0] - 2 * CONSTANTS[f][1]) for f in PAIR}                # K, from v = 0 to v = 1
THETA_R = {f: KELVIN_CM * (CONSTANTS[f][2] - CONSTANTS[f][3] / 2) for f in PAIR}                # K, in the lowest state
_TABLE = {"H2": (5983, 85.35, 0.0000, 117.60), "HD": (5223, 64.26, 0.0000, 122.65), "D2": (4305, 43.03, 0.0001, 126.23),
          "N2": (3352, 2.863, 0.0017, 150.42), "CO": (3084, 2.766, 0.0034, 150.42), "O2": (2239, 2.068, 0.0309, 152.08),
          "HI": (3208, 9.247, 0.0025, 169.36), "Cl2": (798, 0.350, 0.569, 162.00), "I2": (307, 0.054, 0.916, 177.91)}
for _f, (_v, _r, _c, _s) in _TABLE.items():
    assert abs(THETA_V[_f] - _v) < 0.51 and abs(THETA_R[_f] / _r - 1) < 0.015, _f
    assert abs(equal_steps(THETA_V[_f] / 298.15)[2] - _c) < 0.00051 and abs(entropy_of_translation(WEIGHT[_f]) - _s) < 0.0051, _f

ATOMS = ("He", "Ne", "Ar", "Kr", "Xe", "Hg")
assert all(abs(entropy_of_translation(MASS[a]) - s) < 0.0061
           for a, s in zip(ATOMS, (126.15, 146.33, 154.85, 164.09, 169.69, 174.97)))


# ------------------------------------------------------------------------------------------ table H, small grids
def ring(n):
    """The number of states for each energy, in the price of a pair, for n marks in a ring."""
    return Counter(-sum(s[i] * s[(i + 1) % n] for i in range(n)) for s in itertools.product((-1, 1), repeat=n))


def grid(n):
    """The same for n rows of n marks. Each edge is joined to the other edge. The count goes row by row."""
    rows = list(itertools.product((-1, 1), repeat=n))
    inside = {a: -sum(a[i] * a[(i + 1) % n] for i in range(n)) for a in rows}
    pair = {(a, b): -sum(x * y for x, y in zip(a, b)) for a in rows for b in rows}
    total = Counter()
    for first in rows:
        states = {(first, inside[first]): 1}
        for _ in range(n - 1):
            new = Counter()
            for (a, e), ways in states.items():
                for b in rows:
                    new[b, e + pair[a, b] + inside[b]] += ways
            states = new
        for (a, e), ways in states.items():
            total[e + pair[a, first]] += ways
    return total


def ice(n):
    """The number of ways to put arrows on n x n molecules of ice in a square net: two arrows in and two out at each."""
    rows = list(itertools.product((0, 1), repeat=n))

    def between(below, above):
        """The ways of the level arrows of one row, for the upright arrows under it and over it."""
        ways = 0
        for start in (0, 1):
            left = start
            for a, b in zip(below, above):
                left = a + left - b                      # in from below and from the left = out above and to the right
                if left not in (0, 1):
                    break
            else:
                ways += left == start
        return ways

    table = [[between(a, b) for b in rows] for a in rows]
    power = table
    for _ in range(n - 1):
        power = [[sum(x * y for x, y in zip(row, col)) for col in zip(*table)] for row in power]
    return sum(power[i][i] for i in range(len(rows)))


assert ring(4) == {-4: 2, 0: 12, 4: 2}
assert grid(3) == {-18: 2, -10: 18, -6: 48, -2: 198, 2: 144, 6: 102}
FOUR = {32: 2, 24: 32, 20: 64, 16: 424, 12: 1728, 8: 6688, 4: 13568, 0: 20524}
assert grid(4) == {**FOUR, **{-e: n for e, n in FOUR.items()}}
ICE = {n: ice(n) for n in (2, 3, 4, 5)}
assert ICE == {2: 18, 3: 148, 4: 2970, 5: 143224}
assert [round(w ** (1 / n**2), 3) for n, w in ICE.items()] == [2.060, 1.742, 1.648, 1.608]
