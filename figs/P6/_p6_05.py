"""Shared by the figures of P6, Chapter 5: the sum over the levels of a molecule that turns, the ladder of a bond that shakes, the
entropy of the parts, and the things that come back on the pages: a molecule of two atoms, three stairs, a table with bars.

All numbers of the chapter are computed here or in the figure from the temperatures of `_p6_numbers.py`, and an `assert` compares
them with the text.
"""

from math import cos, exp, log, log10, pi, radians, sin, sqrt

from _p6_04 import (BACK, ENERGY, FACTOR, FILL, FULL, GREY, MANY, MARK, MEASURED, R, SMALL, STORE, WAY, arrow, card, entropy_of_translation,
                    graph, hatch, many_bar, measured, named, page, places, power, random, rect, tint, words)
from _p6_numbers import KELVIN_CM, SYMMETRY, THETA_R, THETA_V, WEIGHT, equal_steps, turning

from chb.figlib import elements, models, molecules

ROOM = 298.15
TEX = {"H2": r"H$_2$", "HD": "HD", "D2": r"D$_2$", "HI": "HI", "N2": r"N$_2$", "CO": "CO", "O2": r"O$_2$", "Cl2": r"Cl$_2$",
       "I2": r"I$_2$", "CO2": r"CO$_2$", "H2O": r"H$_2$O", "NH3": r"NH$_3$", "CH4": r"CH$_4$", "He": "He", "Ar": "Ar",
       "CHCl3": r"CHCl$_3$", "BF3": r"BF$_3$", "SF6": r"SF$_6$"}
BEND, SLOW, FAST = (KELVIN_CM * w for w in (667, 1333, 2349))           # carbon dioxide, K
WATER_TURNS = tuple(KELVIN_CM * w for w in (27.877, 14.512, 9.285))      # K
WATER_SHAKES = tuple(KELVIN_CM * w for w in (3657, 1595, 3756))          # K
CO2_TURN = KELVIN_CM * 0.39021                                           # K


# ---------------------------------------------------------------------------------------------- turning
def terms(t, n):
    """The terms of the levels J = 0 to n - 1. t is the temperature divided by that of the turning."""
    return [(2 * j + 1) * exp(-j * (j + 1) / t) for j in range(n)]


def rotor(t):
    """The sum, the energy in kT and the heat capacity in k of a turning line with two unequal ends, term by term."""
    n = int(6 * sqrt(t)) + 12
    w = terms(t, n)
    e = [j * (j + 1) / t for j in range(n)]
    q = sum(w)
    mean = sum(a * b for a, b in zip(w, e)) / q
    return q, mean, sum(a * b * b for a, b in zip(w, e)) / q - mean**2


def shares(t, n):
    """The shares of the levels J = 0 to n - 1."""
    q = rotor(t)[0]
    return [v / q for v in terms(t, n)]


# ---------------------------------------------------------------------------------------------- shaking, and the entropies
def shaking(theta, t):
    """The heat capacity of a ladder in R."""
    x = theta / t
    return equal_steps(x)[2] if x < 300 else 0.0


def s_shaking(theta, t=ROOM):
    """The entropy of a ladder in J/(K mol)."""
    x = theta / t
    return R * (x / (exp(x) - 1) - log(1 - exp(-x)))


def s_turning(theta, s, t=ROOM):
    """The entropy of a line that turns in J/(K mol), with the short formula."""
    return R * (log(t / (s * theta)) + 1)


CO = 2.766          # K, with the four figures that the text prints
assert abs(CO - THETA_R["CO"]) < 2e-4
assert [round(v, 4) for v in terms(10 / CO, 7)] == [1.0, 1.7253, 0.9511, 0.2533, 0.0356, 0.0027, 0.0001]
assert abs(rotor(10 / CO)[0] - 3.9681) < 5e-4 and abs(rotor(ROOM / CO)[0] - 108.125) < 0.02 and abs(turning(ROOM / CO) - 108.125) < 0.02
assert abs(s_turning(THETA_R["N2"], 2) - 41.18) < 0.006 and abs(shaking(BEND, 273.15) - 0.3907) < 1e-4


def heat_of_co2(t):
    """C_p of carbon dioxide in R: the seven halves, the two bends together, the slow stretch and the fast one."""
    return 3.5, 2 * shaking(BEND, t), shaking(SLOW, t), shaking(FAST, t)


def heat_of_o2(t):
    """C_p of oxygen in R."""
    return 3.5 + shaking(THETA_V["O2"], t)


# C_p in R, extrapolated to pressure zero, from masi1952. The authors give a doubt of 0.15 %.
SEEN_CO2 = ((243.15, 4.148), (273.15, 4.324), (323.15, 4.604), (363.15, 4.804))
SEEN_O2 = ((243.15, 3.5123), (273.15, 3.5185), (323.15, 3.5494))
DOUBT = 0.0015
assert [f"{sum(heat_of_co2(t)):.3f}" for t, _ in SEEN_CO2] == ["4.149", "4.326", "4.603", "4.803"], [sum(heat_of_co2(t)) for t, _ in SEEN_CO2]


# ---------------------------------------------------------------------------------------------- drawing
def two_atoms(c, x, y, a, b, turn=0.0, r=0.27, show="symbol", ring=False):
    """A molecule of two atoms with its middle at (x, y); the atom b lies in the direction of turn, in degrees. The balls
    touch a little. ring puts a small ring beside the atom b, so that a reader can follow it."""
    dx, dy = 0.82 * r * cos(radians(turn)), 0.82 * r * sin(radians(turn))
    for s, k in ((a, -1), (b, 1)):
        elements.atom(c, (x + k * dx, y + k * dy), s, r=r * (0.8 if s in ("H", "D") else 1.0), show=show)
    if ring:
        k = 1 + 1.75 / 0.82
        c.circle((x + k * dx, y + k * dy), 0.09, color=ENERGY, width=1.1, fill="white", layer=MARK)


def spin_arrow(c, x, y, r, a0, a1, color="ink", width=1.0, n=40):
    """An arc about (x, y) from the angle a0 to a1 in degrees, with a tip at its end."""
    pts = [(x + r * cos(radians(a0 + (a1 - a0) * i / n)), y + r * sin(radians(a0 + (a1 - a0) * i / n))) for i in range(n + 1)]
    c.path(pts, color=color, width=width, arrow="->")


def axis(c, p, q, turn, tilt, scale, at, color=STORE):
    """A dashed line behind a molecule of `models.molecule`, between two points in angstroms, in the same view."""
    a, b = (models._place(v, turn, tilt, at, scale)[0] for v in (p, q))
    c.segment((float(a[0]), float(a[1])), (float(b[0]), float(b[1])), color=color, width=1.0, dash="dashed", layer=BACK)


def spring(c, p, q, turns=5, high=0.12, color="ink", width=0.9):
    """A zigzag between two points."""
    (x0, y0), (x1, y1) = p, q
    d = sqrt((x1 - x0) ** 2 + (y1 - y0) ** 2)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    pts = [p]
    for i in range(2 * turns):
        s, h = d * (i + 0.5) / (2 * turns), high * (1 if i % 2 else -1)
        pts.append((x0 + s * ux - h * uy, y0 + s * uy + h * ux))
    c.path([*pts, q], color=color, width=width)


def part(c, x0, y0, x1, y1, share, color, lines=False):
    """A field that is filled from the left up to its share."""
    rect(c, x0, y0, x1, y1, color="ink", width=0.7)
    if share > 0.004:
        rect(c, x0, y0, x0 + share * (x1 - x0), y1, color=color, fill=color, k=0.5, width=0.6, layer=FILL)
        if lines:
            hatch(c, x0, y0, x0 + share * (x1 - x0), y1, color=color)


__all__ = ["BACK", "BEND", "CO", "CO2_TURN", "DOUBT", "ENERGY", "FACTOR", "FAST", "FILL", "FULL", "GREY", "KELVIN_CM", "MANY", "MARK",
           "MEASURED", "R", "ROOM", "SEEN_CO2", "SEEN_O2", "SLOW", "SMALL", "STORE", "SYMMETRY", "TEX", "THETA_R", "THETA_V",
           "WATER_SHAKES", "WATER_TURNS",
           "WAY", "WEIGHT", "arrow", "axis", "card", "cos", "elements", "entropy_of_translation", "equal_steps", "exp", "graph", "hatch",
           "heat_of_co2", "heat_of_o2",
           "log", "log10", "many_bar", "measured", "models", "molecules", "named", "page", "part", "pi", "places", "power",
           "radians", "random", "rect", "rotor", "s_shaking", "s_turning", "shaking", "shares", "sin", "spin_arrow", "spring",
           "sqrt", "terms", "tint", "two_atoms", "words"]
