"""Shared by the figures of P1, Chapter 2: the colours of the chapter, the coins, and the kitchen scale.

The masses of the coins are measured: 2000 Belgian coins of one euro, weighed one by one (Shkedy, Aerts and Callaert,
Journal of Statistics Education 14 (2), 2006). RUNNING has the sums of the first n coins of their list, and PACK the
sum of the 250 coins of their first package. Each number that the text gives for the coins is checked here.

NA is the exact number of the SI since 2019, and U the atomic mass constant of CODATA 2022. MOLE has the mass of one mole
in g, and DENSITY a density in g/cm3 of the solid or the liquid at room temperature (PubChem; water at 25 degrees).
JUICE has the shares of the mass, in percent, that an analysis of the crystals from orange juice gave (Szent-Györgyi,
Biochemical Journal 22, 1387, 1928, page 1400), and BURNED the masses in mg of the analysis on page 1397.
GAS has the volume of one mole of six gases in L at 25 degrees and 1 bar, and LIQUID_N2 the density of nitrogen in g/cm3
where it boils at 1 atm, both from the NIST Chemistry WebBook. VM is that of a perfect gas, R times 298.15 K for 1 bar.
"""

import math

from chb.figlib import tint

EURO1 = "#B45309"        # the coin of one euro, orange
EURO2 = "#1D4ED8"        # the coin of two euro, blue
MARK = "#0F6868"         # a line or a word that is not a thing

COIN, COIN2 = 7.50, 8.50                          # g, the official masses
MEAN, SPREAD = 7.5212, 0.0344                     # g, the mean and the standard deviation of all 2000
RUNNING = {1: 7.5, 2: 15.0, 5: 37.6, 10: 75.2, 20: 150.6, 50: 375.9, 100: 752.2, 150: 1128.4, 200: 1504.1, 250: 1879.9}
# u, the mean mass of one atom, from the standard atomic weights
ATOM = {"H": 1.008, "C": 12.011, "O": 15.999, "Na": 22.990, "Cl": 35.45, "Fe": 55.845, "Cu": 63.546}
NA, U = 6.02214076e23, 1.66053906892e-24          # the number in one mole, and u in g
assert abs(1 / (U * NA) - 1) < 1.1e-9             # 1 g is NA times 1 u to about one part in a thousand million
MOLE = {name: sum(k * ATOM[e] for e, k in parts.items()) for name, parts in {
    "water": {"H": 2, "O": 1}, "salt": {"Na": 1, "Cl": 1}, "sugar": {"C": 12, "H": 22, "O": 11},
    "baking soda": {"Na": 1, "H": 1, "C": 1, "O": 3}, "iron": {"Fe": 1}, "copper": {"Cu": 1}}.items()}
DENSITY = {"water": 0.995, "salt": 2.17, "sugar": 1.59, "baking soda": 2.20, "iron": 7.87, "copper": 8.96}
FACE = {"C": tint("ink", 0.4), "H": "white", "O": tint("#C30503", 0.45)}     # a bar that stands for an element
JUICE = {"C": 40.9, "H": 4.5, "O": 54.6}
BURNED = {"sample": 4.600, "CO2": 6.865, "H2O": 1.97}
GAS = {"H2": 24.8041, "He": 24.8014, "CH4": 24.7468, "N2": 24.7849, "O2": 24.7734, "CO2": 24.6663}
GAS_MASS = {"H2": 2.016, "He": 4.0026, "CH4": 16.043, "N2": 28.014, "O2": 31.998, "CO2": 44.009}         # g/mol
VM, LIQUID_N2 = 24.79, 0.8061
assert abs(8.314462618 * 298.15 / 100 - VM) < 0.001
TWENTY, PACK = RUNNING[20], RUNNING[250]
assert round(PACK / (TWENTY / 20)) == 250         # the count from 20 weighed coins is right
assert round(PACK / COIN) == 251                  # the count from the official mass is wrong by one
# How many coins have a mass from x to x + 0.02 g, for all 2000 coins; x is the left edge of the bar.
BARS = {7.20: 1, 7.38: 1, 7.40: 4, 7.42: 5, 7.44: 41, 7.46: 141, 7.48: 333, 7.50: 459, 7.52: 433, 7.54: 311, 7.56: 191,
        7.58: 63, 7.60: 13, 7.62: 2, 7.64: 1, 7.74: 1}
assert sum(BARS.values()) == 2000


def scale(c, x, y, words, w=3.4):
    """A kitchen scale with the middle of its foot at (x, y). Gives the height of its pan."""
    c.path([(x - w / 2 + 0.25, y), (x + w / 2 - 0.25, y), (x + w / 2 - 0.1, y + 0.72), (x - w / 2 + 0.1, y + 0.72)],
           closed=True, fill=tint("ink", 0.86), width=0.8)
    c.rounded_rect(x - w / 2, y + 0.72, x + w / 2, y + 0.86, 0.05, width=0.8, fill=tint("ink", 0.7))
    c.rounded_rect(x - 0.95, y + 0.12, x + 0.95, y + 0.6, 0.06, width=0.5, fill="white")
    c.text((x, y + 0.36), words)
    return y + 0.86


def stack(c, x, y, n, w=0.62, h=0.13, colour=EURO1):
    """n coins on each other, seen from the side, with the middle of the lowest at (x, y). Gives the top."""
    for k in range(n):
        c.rounded_rect(x - w / 2, y + k * h, x + w / 2, y + (k + 1) * h, 0.03, width=0.5, fill=tint(colour, 0.62))
    return y + n * h


def bag(c, x, y, w=2.0, h=1.9, colour=EURO1):
    """A closed bag of cloth, tied at its neck, that stands at (x, y)."""
    knots = [(0.36, 0.0), (0.46, 0.06), (0.51, 0.24), (0.47, 0.48), (0.32, 0.68), (0.14, 0.77), (0.10, 0.82),
             (0.13, 0.88), (0.22, 1.0)]
    side = []
    for i in range(len(knots) - 1):            # a smooth line through the knots (Catmull and Rom)
        q = [knots[max(i - 1, 0)], knots[i], knots[i + 1], knots[min(i + 2, len(knots) - 1)]]
        for t in (0, 0.2, 0.4, 0.6, 0.8):
            side.append(tuple(0.5 * (2 * q[1][d] + (q[2][d] - q[0][d]) * t
                                     + (2 * q[0][d] - 5 * q[1][d] + 4 * q[2][d] - q[3][d]) * t ** 2
                                     + (3 * q[1][d] - q[0][d] - 3 * q[2][d] + q[3][d]) * t ** 3) for d in (0, 1)))
    right = [(x + w * a, y + h * b) for a, b in [*side, knots[-1]]]
    left = [(2 * x - a, b) for a, b in reversed(right)]
    c.path(right + left, closed=True, width=0.9, fill=tint(colour, 0.88))
    c.path([(x - 0.12 * w, y + 0.81 * h), (x + 0.12 * w, y + 0.81 * h)], width=1.8, color=colour)
    return y + h


def bell(x, total=2000, width=0.02):
    """The number of coins that a normal curve with the mean and the spread of the coins has in a bar at x."""
    return total * width * math.exp(-0.5 * ((x - MEAN) / SPREAD) ** 2) / (SPREAD * math.sqrt(2 * math.pi))
