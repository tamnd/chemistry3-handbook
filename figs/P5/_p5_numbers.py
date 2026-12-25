"""The shared numbers of P5: Tables A to F of Section 3.2 of docs/plan/volumes/P5.md, with their sources there, and what
follows from them. A figure takes its number from here, so that a corrected value changes on every page. Correct a number
here and in the plan in the same pull request, and say from which source.

A place is in waves for each centimetre everywhere in this file. Run the file by itself: it computes each table again and
compares it with the plan.
"""

import csv
import math
from pathlib import Path

import numpy as np

H, C, K, NA, E = 6.62607015e-34, 299792458.0, 1.380649e-23, 6.02214076e23, 1.602176634e-19      # exact in the SI
EPS0, U, DEBYE = 8.8541878188e-12, 1.66053906892e-27, 1e-21 / C                                # CODATA 2022, and one debye in C m
HC = 100 * H * C                                                                               # J for one wave in a centimetre
ROOM = 298.0

# Table B: the band of hydrogen chloride, measured, from Table 9 of Plyler, Danti, Blaine and Tidwell 1960 (plyler1960).
# The first number of each pair is the light twin, the second one the heavy twin; R from J = 0, P from J = 1.
HCL_R = [(2906.25, 2904.12), (2925.91, 2923.74), (2944.92, 2942.74), (2963.30, 2961.08), (2981.02, 2978.77), (2998.07, 2995.79),
         (3014.44, 3012.15), (3030.10, 3027.80), (3045.07, 3042.74)]
HCL_P = [(2865.10, 2863.02), (2843.63, 2841.59), (2821.58, 2819.57), (2798.95, 2796.98), (2775.77, 2773.84), (2752.05, 2750.14),
         (2727.79, 2725.93), (2703.02, 2701.20), (2677.74, 2675.96), (2651.98, 2650.23)]

# Table D: the dances of small molecules, from the tables of NIST; the pair of CO2 is seen only in Raman light
DANCES = {"CO2": {"in step": (1285.0, 1388.0), "bend": 667.4, "against": 2349.0}, "H2O": {"in step": 3657.0, "bend": 1595.0, "against": 3756.0},
          "D2O": {"in step": 2671.0, "bend": 1178.0, "against": 2788.0}, "NH3": {"bend": (931.0, 965.0)}, "CH4": {"bend": 1306.0, "against": 3016.0},
          "C2H4": {"out of the plane": 949.0}}

HCL_DIPOLE = 0.072                       # the transition dipole of one step of HCl, in debye (Table E)


# ---------------------------------------------------------------------------------------------- Table A: one light, five numbers
def heat(T=ROOM):
    """The heat of a place as a wavenumber, kT/hc."""
    return K * T / HC


def units(place):
    """(wavelength in um, frequency in THz, energy in eV, energy in kJ/mol) of light with this wavenumber."""
    return 1e4 / place, 100 * C * place / 1e12, HC * place / E, HC * place * NA / 1000


def factor(place, T=ROOM):
    """The Boltzmann factor of a step."""
    return math.exp(-place / heat(T))


def called(place, T=ROOM):
    """Light that is called over light that comes by itself, in the light of a body with the temperature T."""
    return 1 / math.expm1(place / heat(T))


# ---------------------------------------------------------------------------------------------- Table C: two atoms
def _table(name):
    with open(Path(__file__).resolve().parents[2] / "data" / "Q1" / "diatomic-constants" / "extract" / name, encoding="utf-8") as f:
        return list(csv.DictReader(f))


MASS = {row["atom"]: float(row["mass_u"]) for row in _table("masses.csv")}
MASS["Cl37"] = 36.965902602               # the same list of NIST as the other masses (nistisotopes2015)


class Pair:
    """A molecule of two atoms from the constants of data/Q1/diatomic-constants (Huber and Herzberg in the NIST WebBook):
    we, wexe and alpha as wavenumbers, re in pm, mr in u, be from re."""

    def __init__(self, row):
        self.name, self.we, self.wexe = row["formula"], float(row["we"]), float(row["wexe"])
        self.re, self.alpha = 100 * float(row["re_angstrom"]), float(row["alphae"] or 0)
        a, b = MASS[row["atom_a"]], MASS[row["atom_b"]]
        self.mr, self.like = a * b / (a + b), row["atom_a"] == row["atom_b"]
        self.be = turning(self.mr, self.re)

    def b(self, v=0):
        return self.be - self.alpha * (v + 0.5)

    @property
    def d(self):
        """The stretching constant from the rule of Kratzer."""
        return 4 * self.be ** 3 / self.we ** 2

    @property
    def stiffness(self):
        """In N/m, at the floor of the valley."""
        return self.mr * U * (2 * math.pi * 100 * C * self.we) ** 2

    def shaking(self, v):
        return self.we * (v + 0.5) - self.wexe * (v + 0.5) ** 2

    def step(self, v=1):
        """From the lowest state to the state v."""
        return self.shaking(v) - self.shaking(0)


def turning(mr, pm):
    """The rotational constant as a wavenumber, from the reduced mass in u and the length in pm."""
    return H / (8 * math.pi ** 2 * mr * U * (pm * 1e-12) ** 2 * 100 * C)


def length(mr, b):
    """The length in pm from the reduced mass in u and the rotational constant."""
    return 1e12 * math.sqrt(H / (8 * math.pi ** 2 * mr * U * b * 100 * C))


PAIRS = {row["formula"]: Pair(row) for row in _table("constants.csv")}


def crowd(b, T=ROOM, d=0.0, top=None):
    """The share of the molecules in each turning state J = 0, 1, 2 and so on. The nuclei of N2, O2 and I2 change the shares
    of the even and the odd states (P6), and this function leaves that out."""
    top = top or int(6 * math.sqrt(heat(T) / b)) + 10
    n = [(2 * j + 1) * math.exp(-(b * j * (j + 1) - d * (j * (j + 1)) ** 2) / heat(T)) for j in range(top)]
    return [x / sum(n) for x in n]


# ---------------------------------------------------------------------------------------------- lines from constants (Table F)
def turning_lines(b, T=ROOM, d=0.0, top=None):
    """The lines of a turning molecule: (J of the lower state, place, strength). The strength is the crowd times the share of
    the directions times the place times the part that the light which is called gives back; the largest one is 1."""
    lines = []
    for j, n in enumerate(crowd(b, T, d, top)):
        place = 2 * b * (j + 1) - 4 * d * (j + 1) ** 3
        lines.append((j, place, n * (j + 1) / (2 * j + 1) * place * -math.expm1(-place / heat(T))))
    most = max(s for _, _, s in lines)
    return [(j, p, s / most) for j, p, s in lines]


def band(origin, b0, b1, T=ROOM, d=0.0, top=None):
    """The lines of one step of the shaking with turning: (letter, J of the lower state, place, strength), with the four
    factors of Table F: the crowd, (J + 1)/(2J + 1) for R or J/(2J + 1) for P, the square of the transition dipole, which is
    the same for all lines here, and the place. The largest strength is 1."""
    def level(b, j):
        return b * j * (j + 1) - d * (j * (j + 1)) ** 2
    lines = []
    for j, n in enumerate(crowd(b0, T, d, top)):
        for letter, up, share in (("P", j - 1, j / (2 * j + 1)), ("R", j + 1, (j + 1) / (2 * j + 1))):
            if up >= 0:
                place = origin + level(b1, up) - level(b0, j)
                lines.append((letter, j, place, n * share * place))
    most = max(s for *_, s in lines)
    return sorted(((a, j, p, s / most) for a, j, p, s in lines), key=lambda x: x[2])


def from_lines(twin=0):
    """The constants of hydrogen chloride from the measured lines, by least squares: origin, B in the state 0, B in the state 1,
    D, and the largest distance between a line and its place from these constants. twin is 0 for the light one, 1 for the heavy."""
    rows, places = [], []
    for j, pair in enumerate(HCL_R):
        x, y = j * (j + 1), (j + 1) * (j + 2)
        rows.append((1, -x, y, x * x - y * y))
        places.append(pair[twin])
    for j, pair in enumerate(HCL_P, start=1):
        x, y = j * (j + 1), (j - 1) * j
        rows.append((1, -x, y, x * x - y * y))
        places.append(pair[twin])
    a, p = np.array(rows, float), np.array(places)
    best = np.linalg.lstsq(a, p, rcond=None)[0]
    return (*(float(v) for v in best), float(np.abs(a @ best - p).max()))


# ---------------------------------------------------------------------------------------------- Table E: how strong, long and wide
def falls(place, debye):
    """How often a lifted molecule falls by itself in a second, from the place and the transition dipole."""
    return 16 * math.pi ** 3 * (100 * C * place) ** 3 * (debye * DEBYE) ** 2 / (3 * EPS0 * H * C ** 3)


def width_of_life(seconds):
    """The full width at half height that belongs to a life."""
    return 1 / (2 * math.pi * 100 * C * seconds)


def width_of_motion(place, mass, T=ROOM):
    """The full width at half height from the motion, for a molecule with this mass in u."""
    return place * math.sqrt(8 * K * T * math.log(2) / (mass * U * C ** 2))


def gauss(x, middle, full):
    """A line of height 1 with the full width at half height `full`: the shape from motion."""
    return math.exp(-4 * math.log(2) * ((x - middle) / full) ** 2)


def lorentz(x, middle, full):
    """A line of height 1 with the full width at half height `full`: the shape from a life."""
    return 1 / (1 + (2 * (x - middle) / full) ** 2)


# ---------------------------------------------------------------------------------------------- the plan again
def check():
    """Each table of the plan again. A wrong number stops here."""
    def near(a, b, rel=0.006):
        assert abs(a - b) <= rel * abs(b), (a, b)

    for T, k in ((ROOM, 207.1), (100, 69.5), (1000, 695)):
        near(heat(T), k, 0.001)
    for place, um, thz, ev, kj, f in ((1, 1e4, 0.0300, 0.000124, 0.0120, 0.995), (3.845, 2600, 0.115, 0.000477, 0.0460, 0.982), (668.0, 14.97, 20.0, 0.0828, 7.99, 0.040),
                                      (2143, 4.666, 64.3, 0.266, 25.6, 3.2e-5), (2886, 3.465, 86.5, 0.358, 34.5, 8.9e-7), (18182, 0.550, 545, 2.254, 217.5, None),
                                      (50000, 0.200, 1499, 6.199, 598, None)):
        for a, b in zip(units(place), (um, thz, ev, kj), strict=True):
            near(a, b)
        if f:
            near(factor(place), f, 0.02)
    assert round(-18182 / heat() / math.log(10)) == -38 and round(-50000 / heat() / math.log(10)) == -105
    near(called(3.845), 53, 0.02)
    near(called(667), 0.042, 0.02)

    light, heavy = from_lines(0), from_lines(1)
    for a, b, t in zip(light, (2885.97, 10.439, 10.136, 5.3e-4), (0.02, 0.002, 0.002, 1e-5), strict=False):
        assert abs(a - b) <= t, (a, b)
    for a, b, t in zip(heavy, (2883.87, 10.424, 10.121), (0.02, 0.002, 0.002), strict=False):
        assert abs(a - b) <= t, (a, b)
    assert light[4] <= 0.03 >= heavy[4], (light[4], heavy[4])
    hcl = PAIRS["HCl"]
    near(length(hcl.mr, light[1] + (light[1] - light[2]) / 2), 127.5, 0.0005)
    near(hcl.mr * U * (2 * math.pi * 100 * C * light[0]) ** 2, 481, 0.002)

    for name, mr, be, step, k, top in (("HCl", 0.9796, 10.593, 2885.3, 516, 3), ("CO", 6.8562, 1.931, 2143.2, 1902, 7), ("N2", 7.0015, 1.998, 2329.9, 2295, None),
                                       ("O2", 7.9975, 1.446, 1556.2, 1177, None), ("I2", 63.452, 0.0374, 213.3, 172, 52)):
        p = PAIRS[name]
        near(p.mr, mr, 0.0002)
        near(p.be, be, 0.001)
        near(p.step(), step, 0.0002)
        near(p.stiffness, k, 0.002)
        if top:
            n = crowd(p.b(), d=p.d)
            assert n.index(max(n)) == top, (name, n.index(max(n)))

    for life, w in ((10e-15, 531), (1e-12, 5.31), (100e-12, 0.0531), (10e-9, 0.00053), (25e-3, 2e-10)):
        near(width_of_life(life), w, 0.07)
    near(width_of_motion(2143, 28), 0.0050, 0.02)
    near(width_of_motion(2886, 36), 0.0060, 0.02)
    near(width_of_motion(115.27e3, 28), 0.27, 0.02)                   # both in MHz
    near(1000 / falls(2886, HCL_DIPOLE), 26, 0.03)

    lines = band(*light[:3], d=light[3])
    r = {j: s for a, j, _, s in lines if a == "R"}
    assert max(r, key=r.get) == 2
    near(r[3] / r[2], 0.99, 0.005)
    a = turning_lines(PAIRS["CO"].b(), d=PAIRS["CO"].d)[0]
    near(a[1], 3.845, 0.001)
    return "the tables of the plan hold"


if __name__ == "__main__":
    print(check())
