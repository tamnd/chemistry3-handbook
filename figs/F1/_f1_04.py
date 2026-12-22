"""Shared by the figures of F1, Chapter 4: the colours of the chapter, its two tables, and the numbers of the text.

The air of Mauna Loa comes from data/P2/scripps-o2-mlo, and the sugar of 1850 from data/F1/wilhelmy-1850. Each number
that the text gives from them is checked here with an `assert`.
"""

import math
import os
import random

import numpy as np

from chb.figlib import physics as ph

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter: one for the curve or the readings, two for slopes. All have 4:1 or more on white.
AIR = "#4C7391"          # carbon dioxide of the air, grey-blue
SUGAR = "#8A5A12"        # the turn of the light by the sugar of 1850, brown
SLOPE = "#B3471B"        # a slope, or the first of two, red-brown
OTHER = "#0F6868"        # the second slope, green
THIRD = "#5B3E8C"        # the third slope, violet


# ------------------------------------------------------------------------------- the air of Mauna Loa (scripps2026)
_air = ph.read_table(os.path.join(ROOT, "data", "P2", "scripps-o2-mlo", "extract", "monthly.csv"))
_ok = np.isfinite(_air["co2_ppm"])
YEAR, CO2 = _air["date"][_ok], _air["co2_ppm"][_ok]    # year as a decimal number, and ppm
_MONTH = {(int(y), int(m)): i for i, (y, m) in enumerate(zip(_air["year"], _air["month"], strict=True))}


def air(year, month):
    """(date, ppm) of one month."""
    i = _MONTH[year, month]
    return float(_air["date"][i]), float(_air["co2_ppm"][i])


def chord(p, q):
    """The slope of the straight line through two points."""
    return (q[1] - p[1]) / (q[0] - p[0])


assert air(2025, 5)[1] == 429.66 and air(2025, 9)[1] == 424.11 and air(2024, 5)[1] == 426.62
assert round(air(2025, 9)[1] - air(2025, 5)[1], 2) == -5.55
assert round(chord(air(2025, 5), air(2025, 9)), 1) == -16.5
GROWTH = air(2025, 5)[1] - air(2024, 5)[1]             # ppm in the 12 months from May to May, so ppm per year
assert round(GROWTH, 2) == 3.04
assert round(air(2025, 9)[1] - air(2024, 9)[1], 2) == 2.51
assert air(1995, 5)[1] == 363.16 and round((air(2025, 5)[1] - air(1995, 5)[1]) / 30, 2) == 2.22


# ------------------------------------------------------------------------------- the sugar of 1850 (wilhelmy1850)
_run = ph.read_table(os.path.join(ROOT, "data", "F1", "wilhelmy-1850", "extract", "run.csv"))
T, TURN = _run["t_min"], _run["rotation_deg"]          # min, degrees
END = -0.3966 * TURN[0]                                # degrees, the end of the turn, computed as in the paper
assert len(T) == 20 and round(END, 2) == -18.54


def turn(t):
    """(time, angle) of one reading."""
    return float(t), float(TURN[list(T).index(t)])


assert turn(15)[1] == 43.75 and turn(60)[1] == 35.75
for _a, _b, _want in ((15, 60, -0.178), (60, 240, -0.135), (15, 630, -0.087), (240, 630, -0.055), (0, 15, -0.200)):
    assert round(chord(turn(_a), turn(_b)), 3) == _want


# ------------------------------------------------------------------------------- the tablet on the scale
N_A, M_CO2 = 6.02214076e23, 44.009                     # 1/mol, g/mol
PER_SECOND = 0.1 / 10 / M_CO2 * N_A                    # molecules of CO2 in a second, when 0.1 g leaves in 10 s
assert math.isclose(PER_SECOND, 1.37e20, rel_tol=5e-3)


# ------------------------------------------------------------------------------- one mole of gas at 298.15 K
NRT = 8.31446261815324 * 298.15 / 100                  # L bar: the volume in litres at 1 bar
assert round(NRT, 2) == 24.79 and round(NRT / 2 - NRT, 2) == -12.39
assert round((NRT / 1.1 - NRT) / 0.1, 2) == -22.54 and round((NRT / 1.01 - NRT) / 0.01, 2) == -24.54


# ------------------------------------------------------------------------------- 100 g of ice in 100 g of water, 100 W
MELTED = 100 / 18.015 * 6007 / 100 / 60                # min, until the last ice is gone (feistel2006, table 19)
WARMING = 100 / (200 * 4.18) * 60                      # K/min, the slope after that
assert round(MELTED, 1) == 5.6 and round(WARMING, 1) == 7.2


# ------------------------------------------------------------------------------- one nanogram of technetium-99m (lnhb)
HALF = 6.0067                                          # h
K_TC = math.log(2) / HALF                              # 1/h
N_TC = 1e-9 / 98.906 * N_A                             # nuclei at the start
PER_S = K_TC / 3600 * N_TC                             # decays in a second at the start
assert round(K_TC / 3600 * 1e5, 3) == 3.205 and round(N_TC / 1e12, 2) == 6.09 and round(PER_S / 1e8, 2) == 1.95


# ------------------------------------------------------------------------------- the law of Arrhenius for 50 kJ/mol
def rise(celsius, energy=50000.0):
    """ln of the rate constant over its value at 25 °C."""
    return energy / 8.31446261815324 * (1 / 298.15 - 1 / (celsius + 273.15))


PER_K = 50000.0 / 8.31446261815324 / 298.15 ** 2       # 1/K, the slope of ln k at 25 °C
assert round(PER_K, 4) == 0.0676 and round(rise(35), 2) == 0.65 and round(math.exp(rise(35)), 2) == 1.92
assert round(math.exp(10 * PER_K), 2) == 1.97


# ------------------------------------------------------------------------------- slopes from the readings of 1850
def steps():
    """The slope between each reading and the next one: a list of (start, end, slope)."""
    return [(float(a), float(b), float((y - x) / (b - a))) for a, b, x, y in zip(T, T[1:], TURN, TURN[1:], strict=False)]


FOUR = ((7.5, 0, 15), (60, 45, 75), (240, 210, 270), (450, 390, 510))    # the middle and the two ends, min
SLOPES = [chord(turn(a), turn(b)) for _, a, b in FOUR]
REST = [(TURN[0] + TURN[1]) / 2 - END, turn(60)[1] - END, turn(240)[1] - END, turn(450)[1] - END]    # degrees
assert [round(s, 4) for s in SLOPES] == [-0.2, -0.1667, -0.1125, -0.0437] or [round(s, 3) for s in SLOPES] == [-0.2, -0.167, -0.113, -0.044]
assert [round(float(x), 2) for x in REST] == [63.79, 54.29, 30.04, 14.04]
assert [round(float(s / x), 4) for s, x in zip(SLOPES, REST, strict=True)] == [-0.0031, -0.0031, -0.0037, -0.0031]


# ------------------------------------------------------------------------------- a curve whose slope is known
K, SIGMA, MID = 0.1, 0.01, 10.0                        # 1/min, the error of a reading, and the time in min


def noise_error(h):
    """The error of the slope from two readings h before and h after, from the errors of the readings (1/min)."""
    return math.sqrt(2) * SIGMA / (2 * h)


def bend_error(h):
    """The same from the bend of exp(-0.1 t) at 10 min (1/min)."""
    return K * math.exp(-K * MID) * (math.sinh(K * h) / (K * h) - 1)


assert (round(noise_error(4), 4), round(bend_error(4), 4), round(K * math.exp(-1), 4)) == (0.0018, 0.0010, 0.0368)


# ------------------------------------------------------------------------------- the density of water at 1.013 bar (nistfluid2026)
_water = ph.read_table(os.path.join(ROOT, "data", "F1", "nist-water", "extract", "density-1atm.csv"))
WARMTH, DENSITY = _water["t_C"], _water["density_kg_m3"]                        # °C, kg/m³
WATER_SLOPES = np.diff(DENSITY) / np.diff(WARMTH)                               # kg/m³ per degree, between neighbours
assert [round(float(s), 4) for s in WATER_SLOPES[:6]] == [0.0412, 0.0242, 0.0077, -0.0083, -0.0237, -0.0386]


def top(x0, h, below, middle, above):
    """The top of the parabola through three readings at equal distances h."""
    return x0 - h * (above - below) / (2 * (above - 2 * middle + below))


TOP = top(4, 1, *DENSITY[2:5])                                                  # °C
assert round(TOP, 2) == 3.98 and round(top(4, 2, *DENSITY[1:6:2]), 2) == 4.00
assert round(3.5 + WATER_SLOPES[2] / (WATER_SLOPES[2] - WATER_SLOPES[3]), 2) == 3.98


# ------------------------------------------------------------------------------- technetium-99m from molybdenum-99 (lnhb)
K_MO, SHARE = math.log(2) / (2.7479 * 24), 0.876       # 1/h, and the part of the molybdenum that goes through Tc-99m
PRE = 100 * SHARE * K_MO / (K_TC - K_MO)


def grown(t):
    """Nuclei of Tc-99m at t hours after the washing, for each 100 nuclei of Mo-99 at the time 0."""
    return PRE * (math.exp(-K_MO * t) - math.exp(-K_TC * t))


def growth(t):
    """The slope of `grown`, in 1/h."""
    return PRE * (K_TC * math.exp(-K_TC * t) - K_MO * math.exp(-K_MO * t))


FULLEST = math.log(K_TC / K_MO) / (K_TC - K_MO)        # h
assert round(FULLEST, 1) == 22.8 and abs(growth(FULLEST)) < 1e-12 and round(grown(FULLEST), 1) == 6.3
assert all(0.999 < grown(FULLEST + d) / grown(FULLEST) < 1 for d in (-1, 1))


# ------------------------------------------------------------------------------- the Mays of Mauna Loa, ten years apart
MAYS = [air(y, 5)[1] for y in (1995, 2005, 2015, 2025)]
assert MAYS == [363.16, 382.05, 404.51, 429.66]
assert [round((b - a) / 10, 3) for a, b in zip(MAYS, MAYS[1:], strict=False)] == [1.889, 2.246, 2.515]


# ------------------------------------------------------------------------------- the home lab slo-tablet, simulated
LOST, SHAKE = 0.5, 0.006                               # g, the loss at the end and the random error of a reading


def tablet_k(celsius):
    """The slope over what is left, in 1/s: an invented rule that doubles for each 12 degrees."""
    return 0.025 * 2 ** ((celsius - 22) / 12)


LAST = {10: 420, 22: 240, 34: 120}                     # s, the last reading of each run


def _tablets():
    """The loss in g at each 5 s for the three runs, as the scale shows it, with the fixed seed 1."""
    rng, runs = random.Random(1), {}
    for celsius, last in LAST.items():
        k = tablet_k(celsius)
        runs[celsius] = {0: 0.0} | {t: round(LOST * (1 - math.exp(-k * t)) + rng.gauss(0, SHAKE), 2)
                                    for t in range(5, last + 1, 5)}
    return runs


TABLET = _tablets()
TABLET_END = {c: round(sum(r[LAST[c] - d] for d in (0, 5, 10)) / 3, 2) for c, r in TABLET.items()}


def tablet_slope(celsius, middle, run):
    """(slope in g/s, what is left in g, the quotient in 1/s) from the readings run/2 before and after the middle."""
    r = TABLET[celsius]
    s, left = (r[middle + run // 2] - r[middle - run // 2]) / run, TABLET_END[celsius] - r[middle]
    return s, left, s / left


assert [tablet_k(c) for c in LAST] == [0.0125, 0.025, 0.05] and TABLET_END == {10: 0.49, 22: 0.50, 34: 0.51}
assert [round(tablet_slope(10, m, 40)[2], 4) for m in (20, 60, 120)] == [0.0125, 0.0141, 0.0125]
assert [round(tablet_slope(22, m, 20)[2], 3) for m in (10, 30, 50)] == [0.024, 0.028, 0.020]
assert [round(tablet_slope(34, m, d)[2], 3) for m, d in ((5, 10), (15, 10), (30, 20))] == [0.050, 0.050, 0.046]
