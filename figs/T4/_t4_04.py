"""Shared by the figures of T4, Chapter 4: the ammonia at equilibrium, the table of 1923, the rate of a model catalyst, the loop, the
beds, and an iron surface. The equilibrium comes from _t4_numbers.py with heat capacities that stay at their value at 25 °C, as in
Table B of the plan. The heat of the hot reaction and the warming of the gas follow the temperature (NIST Chemistry WebBook). An
`assert` compares each printed number of the chapter. Gases are ideal gases, so every curve is a model."""

import csv
import math
import os

from _t4_03 import *  # noqa: F403
from _t4_03 import __all__ as _all
from _t4_03 import MASS, pt, root, tint
from _t4_numbers import AMMONIA, ATM, GAS, NH3, R, WEIGHT, ammonia, constant, warmed
from _t4_numbers import WARM as _warm

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FAR, FAST = "#1864AB", "#C2410C"              # the two questions of the chapter keep their colours in every graph
IRON, KALI, STONE = "#7A6A5F", "#6D28D9", "#A8A29E"
STEEL = "#64748B"

# ------------------------------------------------------------------------------------------ the table of 1923
MEASURED = {}
with open(os.path.join(ROOT, "data/P2/larson-dodge-1923/extract/table-1.csv"), newline="", encoding="utf-8") as _f:
    for _r in csv.DictReader(_f):
        MEASURED[int(_r["T_C"]), int(_r["p_atm"])] = float(_r["percent_NH3"])


def share(celsius, bar):
    """The ammonia at equilibrium in percent of the moles, from one part of nitrogen and three of hydrogen."""
    return 100 * ammonia(celsius, bar)


def rests(percent, bar):
    """The temperature at which this share of ammonia is the equilibrium."""
    return root(lambda t: ammonia(t, bar) - percent / 100, 0, 1200)


def needs(percent, celsius):
    """The pressure in bar at which this share of ammonia is the equilibrium."""
    y = percent / 100
    return y / (1 - y) ** 2 / (constant("ammonia", celsius) * math.sqrt(27) / 16)


# ------------------------------------------------------------------------------------------ the rate, the best line
def rate(celsius, hill=100, at=450):
    """The rate of a step with this activation energy in kJ/mol, against the rate at the temperature `at`."""
    return math.exp(-1000 * hill / R * (1 / (celsius + 273.15) - 1 / (at + 273.15)))


def best(celsius, hill=100, heat=50):
    """The temperature of the highest rate when `celsius` is the equilibrium temperature of the gas."""
    t = celsius + 273.15
    return t / (1 + R * t / (1000 * heat) * math.log((hill + heat) / hill)) - 273.15


# ------------------------------------------------------------------------------------------ the loop
def plant(purge, once=0.15):
    """(share of the fresh gas that becomes ammonia, what enters the converter for one mole of fresh gas)."""
    d = 1 - (1 - once) * (1 - purge)
    return once / d, 1 / d


def argon(purge, rounds, once=0.15, fresh=0.01):
    """The share of argon in percent of the gas before the converter, round after round."""
    good, dull, out = 1 - fresh, fresh, []
    for _ in range(rounds + 1):
        out.append(100 * dull / (good + dull))
        good, dull = good * (1 - once) * (1 - purge) + 1 - fresh, dull * (1 - purge) + fresh
    return out


# ------------------------------------------------------------------------------------------ the gas heats itself
_table = {**_warm, "NH3": ((1400, 19.99563, 49.77119, -15.37599, 1.921168, 0.189174),),
          "N2": ((500, 28.98641, 1.853978, -9.647459, 16.63537, 0.000117), (2000, 19.50583, 19.88705, -8.598535, 1.369784, 0.527601))}


def _warmed(gas, celsius):
    _warm.update(_table)
    try:
        return warmed(gas, celsius + 273.15)[0]
    finally:
        for g in ("NH3", "N2"):
            del _warm[g]


def heat(celsius):
    """The heat of the reaction for one mole of ammonia in kJ, with heat capacities that follow the temperature."""
    return GAS["NH3"][0] + (_warmed("NH3", celsius) - 0.5 * _warmed("N2", celsius) - 1.5 * _warmed("H2", celsius)) / 1000


def warms(start, y0, y1):
    """The rise in K when the gas goes from y0 to y1 percent of ammonia and no heat leaves."""
    y0, y1 = y0 / 100, y1 / 100
    made = (y1 - y0) / (1 + y1)
    gas = {"NH3": y0 + made, "N2": (1 - y0) / 4 - made / 2, "H2": 3 * (1 - y0) / 4 - 1.5 * made}
    q = -1000 * heat(start) * made
    return root(lambda t: sum(n * (_warmed(g, t) - _warmed(g, start)) for g, n in gas.items()) - q, start, start + 900) - start


BAR, GAP, STARTS = 200, 20, (400, 430, 410)     # three beds on paper: 200 bar, each ends 20 K below its equilibrium


def beds(starts=STARTS, y=3.0, gap=GAP, bar=BAR):
    """The ends of the beds: a list of (start temperature, share before, end temperature, share after)."""
    out = []
    for t0 in starts:
        y1 = root(lambda v, t0=t0, y=y: t0 + warms(t0, y, v) - rests(v, bar) + gap, y + 1e-6, 40)
        out.append((t0, y, t0 + warms(t0, y, y1), y1))
        y = y1
    return out


# ------------------------------------------------------------------------------------------ what the pages print
KELVIN = {t: constant("ammonia", t) for t in (375, 400, 425, 450, 475, 500)}
assert [float(f"{KELVIN[t]:.3g}") for t in (375, 400, 425, 450, 475, 500)] == [0.0176, 0.0121, 0.0085, 0.0061, 0.00447, 0.00333]
assert [round(share(t, 200), 1) for t in (400, 450, 500)] == [34.1, 23.3, 15.5] and round(share(400, 100 * ATM), 1) == 23.3
assert round(share(300, 200), 1) == 61.5
assert [round(needs(15, t)) for t in (400, 450, 500)] == [53, 105, 192]
assert [round(100 * rate(t)) for t in (350, 400, 425, 500)] == [7, 29, 55, 293]
assert [round(100 * plant(p)[0]) for p in (0, 0.01, 0.02, 0.05)] == [100, 95, 90, 78]
assert [round(plant(p)[1], 1) for p in (0, 0.01, 0.02, 0.05)] == [6.7, 6.3, 6.0, 5.2]
assert (round(heat(400), 1), round(heat(25), 1), round(warms(400, 3, 10))) == (-52.5, -46.1, 112)
assert (round(AMMONIA["methane"], 1), round(AMMONIA["lhv"], 1), round(-GAS["NH3"][0] / NH3, 1)) == (20.6, 18.6, 2.7)
assert round(240 * WEIGHT["N"] / NH3 / 8.1, 1) == 24.4


# ------------------------------------------------------------------------------------------ an iron surface
def iron(c, x, y, n, rows=2, r=0.19, colour=IRON):
    """Rows of iron atoms with the middle of the first one at (x, y). Gives the height at which an atom of radius r sits on it."""
    for i in range(n):
        for j in range(rows):
            c.circle((x + 2 * r * i + r * (j % 2), y - 1.74 * r * j), r, color=colour, width=0.7, fill=tint(colour, 0.5))
    return y + 1.9 * r


def ball(c, x, y, what, r=0.24):
    """One atom of a molecule that sits on the metal."""
    pt.molecule(c, (x, y), what, r=r)


__all__ = [*_all, "AMMONIA", "ATM", "BAR", "FAR", "FAST", "GAP", "IRON", "KALI", "MEASURED", "ROOT", "STARTS", "STEEL", "STONE", "argon", "ball", "beds", "best", "heat", "iron", "needs", "plant", "rate",
           "rests", "share", "warms"]
