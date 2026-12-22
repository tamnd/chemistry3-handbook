"""Shared by the figures of F1, Chapter 5: the colours of the chapter, the heat capacity of ice, and the numbers of the text.

The heat capacity comes from data/P2/iapws-ice-water, for one mole of ice. Each number that the text gives from it is
checked here with an `assert`.
"""

import csv
import math
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")

# The colours of the chapter. All have 4:1 or more on white.
CURVE = "#4C7391"        # the height: a heat capacity, a rate, a current; grey-blue
AREA = "#0F6868"         # an area, or the lower sum; green
GAP = "#B3471B"          # what is too much, or the gap between two sums; red-brown
THIRD = "#5B3E8C"        # a second curve or area; violet


# ------------------------------------------------------------------------------- one mole of ice (iapws2009)
with open(os.path.join(ROOT, "data", "P2", "iapws-ice-water", "extract", "ice-heat-capacity.csv")) as _f:
    ICE = [(float(row["T_K"]), float(row["Cp_J_per_mol_K"])) for row in csv.DictReader(_f)]    # K, J/K for one mole
WAY = [p for p in ICE if p[0] >= 20]                   # from 20 K to the melting point


def cp(t):
    """The heat capacity of one mole of ice in J/K at t kelvin, straight between the lines of the table."""
    for (t0, c0), (t1, c1) in zip(ICE, ICE[1:], strict=False):
        if t0 <= t <= t1:
            return c0 + (c1 - c0) * (t - t0) / (t1 - t0)
    raise ValueError(t)


def sums(points):
    """(the low sum, the high sum) of the strips between the points of a rising curve."""
    pairs = list(zip(points, points[1:], strict=False))
    return sum(p[1] * (q[0] - p[0]) for p, q in pairs), sum(q[1] * (q[0] - p[0]) for p, q in pairs)


def cut(n, a=20.0, b=270.0):
    """The points of n strips of the same width."""
    return [(a + i * (b - a) / n, cp(a + i * (b - a) / n)) for i in range(n + 1)]


LOW, HIGH = sums(WAY)
HEAT = (LOW + HIGH) / 2                                # J, the heat from 20 K to 273.15 K
FLAT = WAY[-1][1] * 253.15                             # J, the rectangle with the last value
assert (round(LOW), round(HIGH), round(HEAT), round(FLAT)) == (5191, 5546, 5369, 9562)
assert round(FLAT / HEAT, 2) == 1.78 and round(WAY[0][1] * 253.15) == 508
assert [tuple(round(s) for s in sums(cut(n))) for n in (5, 10, 25)] == [(4349, 6116), (4804, 5688), (5074, 5427)]
assert all(abs((sums(cut(n))[1] - sums(cut(n))[0]) / (250 / n * (cp(270) - cp(20))) - 1) < 1e-9 for n in (5, 10, 25))


def heat(t):
    """The heat in J for one mole of ice from 20 K to t: the area under the straight pieces of the table."""
    ends = [p for p in WAY if p[0] < t] + [(t, cp(t))]
    return sum((p[1] + q[1]) / 2 * (q[0] - p[0]) for p, q in zip(ends, ends[1:], strict=False))


assert (round(heat(170)), round(heat(260)), round(heat(270)), round(heat(273.15))) == (2165, 4884, 5250, 5369)
assert round((heat(270) - heat(260)) / 10, 1) == 36.7


# ------------------------------------------------------------------- the current of ex:are-charge (invented numbers)
I0, TAU = 0.50, 600.0                                  # A, s


def current(t):
    return I0 * math.exp(-t / TAU)


def charge(t):
    return I0 * TAU * (1 - math.exp(-t / TAU))


assert round(current(600), 2) == 0.18 and round(charge(600)) == 190 and abs(charge(1e6) - 300) < 1e-9
assert round(charge(600) / 96485.33212 / 2 * 63.546 * 1000) == 62 and round(300 / 96485.33212 / 2 * 63.546 * 1000) == 99


# ------------------------------------------------------------------- one mole of gas from 10 L to 20 L at 25 °C (ex:are-work)
RT = 8.314462618 * 298.15 / 100                        # L bar, for one mole; 1 L bar is 100 J


def isotherm(v):
    """The pressure in bar of one mole of ideal gas in v litres at 25 °C."""
    return RT / v


def steps_of_work(n, a=10.0, b=20.0):
    """The work in J that the gas gives in n steps of the same volume, each against the pressure at its end."""
    w = (b - a) / n
    return sum(isotherm(a + (i + 1) * w) * w * 100 for i in range(n))


assert [round(steps_of_work(n)) for n in (1, 2, 10)] == [1239, 1446, 1658]
assert round(RT * 100 * math.log(2)) == 1718 and round(isotherm(10) * 10 * 100) == 2479


# ------------------------------------------------------------------- tops of strips, tested on the work of the gas (J)
def trapezoids(f, n, a, b):
    """The area of n strips with slanted tops."""
    w = (b - a) / n
    return w * ((f(a) + f(b)) / 2 + sum(f(a + i * w) for i in range(1, n)))


def simpson(f, n, a, b):
    """The area with parabolas over pairs of strips; n is even."""
    return (4 * trapezoids(f, n, a, b) - trapezoids(f, n // 2, a, b)) / 3


def push(v):
    """The pressure of the gas in J per litre."""
    return isotherm(v) * 100


GAS = RT * 100 * math.log(2)                           # J, the exact work of ex:are-work
assert [round(trapezoids(push, n, 10, 20), 1) for n in (1, 2, 4, 10)] == [1859.2, 1755.9, 1727.9, 1719.8]
assert [round(simpson(push, n, 10, 20), 1) for n in (2, 4, 10)] == [1721.5, 1718.5, 1718.3]


# ------------------------------------------------------------------- peaks of a chromatogram (invented numbers): mV, s
def peak(t, h, s, at=0.0):
    """A bell curve of the height h and the width s about the time `at`."""
    return h * math.exp(-(((t - at) / s) ** 2) / 2)


def peak_area(h, s):
    return h * s * math.sqrt(2 * math.pi)


A_PEAK, B_PEAK = (100.0, 2.0), (50.0, 5.0)             # (mV, s)
assert round(peak_area(*A_PEAK)) == 501 and round(peak_area(*B_PEAK)) == 627
HALF_WIDTH = 2 * math.sqrt(2 * math.log(2))            # the width at half height, in units of s
assert round(HALF_WIDTH, 3) == 2.355 and round(math.sqrt(2 * math.pi) / HALF_WIDTH, 3) == 1.064


# ------------------------------------------------------------------- endless ranges and means
LIFE = 6.0067                                          # h, the half-life of technetium-99m (lnhb)
MEAN_LIFE = LIFE / math.log(2)
MEAN_CP = HEAT / 253.15                                # J/K, the mean heat capacity of the ice
assert round(MEAN_LIFE, 2) == 8.67 and round(MEAN_CP, 1) == 21.2 and round((WAY[0][1] + WAY[-1][1]) / 2, 1) == 19.9
assert round((heat(273.15) - heat(200)) / 73.15, 1) == 33.0

C0, KE, KA = 12.5, math.log(2) / 4, 0.9                # mg/L, 1/h, 1/h: the drug of ex:are-drug, invented


def injected(t):
    return C0 * math.exp(-KE * t)


def swallowed(t):
    """The same amount through a tablet that dissolves with the rate constant KA."""
    return C0 * KA / (KA - KE) * (math.exp(-KE * t) - math.exp(-KA * t))


assert round(C0 / KE) == 72 and abs(trapezoids(swallowed, 20000, 0, 200) / (C0 / KE) - 1) < 1e-5


# ------------------------------------------------------------------- the data lab lab:are-ice, with the table as it is printed
TABLE = [(t, round(h, 2)) for t, h in WAY]             # K, J/K
TABLE_S = [(t, round(h / t, 4)) for t, h in TABLE]     # K, J/K for each kelvin


def slanted(points):
    """The area of the strips with slanted tops between the points."""
    return sum((p[1] + q[1]) / 2 * (q[0] - p[0]) for p, q in zip(points, points[1:], strict=False))


assert len(TABLE) == 27 and TABLE[25][0] == 270
LAB = [(slanted(tab[:26][::5]), slanted(tab[:26]), slanted(tab[25:])) for tab in (TABLE, TABLE_S)]    # wide, narrow, last
assert [round(x, 1) for x in LAB[0]] == [5232.5, 5250.4, 118.3] and [round(x, 2) for x in LAB[1]] == [35.88, 36.75, 0.44]
assert round(LAB[0][1] + (LAB[0][1] - LAB[0][0]) / 24, 1) == 5251.1 and round(LAB[1][1] + (LAB[1][1] - LAB[1][0]) / 24, 2) == 36.78
assert round(LAB[1][1] + LAB[1][2] + TABLE[0][1] / 3, 2) == 37.85
