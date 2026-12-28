"""Shared by the figures of T4, Chapter 9 "Cracking": the model rate, the way back, the soot of the picture, and the measured yields.

The rate of ethane is a model: k = 4.5e13 exp(-272 kJ/mol / RT) in 1/s, chosen so that the half-life is about 6 s at 700 °C and
0.07 s at 850 °C. The rate of the soot is invented for the picture. Every page that uses one of them says so.
"""

import math
import os

from _t4 import *
from _t4 import __all__ as _all
from _t4_numbers import GAS, R, constant, ethane, molar, standard, turning

from chb.figlib import FULL, figure

ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
FEED, GOOD, SOOT, STEAM = "#465B73", "#0F6868", "#3F3F46", "#2F6FB0"        # ethane, ethene, soot, steam
A1, E1 = 4.5e13, 272e3
A2, E2 = 1.6e9, 200e3                                                     # the invented soot


def rate(celsius):
    """The model rate constant of ethane in 1/s."""
    return A1 * math.exp(-E1 / (R * (celsius + 273.15)))


def half(celsius):
    return math.log(2) / rate(celsius)


def soot_rate(celsius):
    return A2 * math.exp(-E2 / (R * (celsius + 273.15)))


def run(celsius=850, seconds=1.0, bar=2.0, steam=0.5, soot=True, n=4000):
    """One mole of ethane in a tube: lists of the time and of the shares of ethane, ethene and soot, with the way back.
    Ethene that breaks gives soot and two hydrogens. Fourth-order steps of equal length."""
    k, big, s = rate(celsius), constant("ethene", celsius), soot_rate(celsius) if soot else 0.0

    def slope(b, c):
        a, h = 1 - b - c, b + 3 * c
        total = a + b + h + steam
        r = k * (a - b * h * bar / (total * big))
        return r - s * b, s * b

    b = c = 0.0
    dt = seconds / n
    out = [(0.0, 1.0, 0.0, 0.0)]
    for i in range(n):
        p1, q1 = slope(b, c)
        p2, q2 = slope(b + dt * p1 / 2, c + dt * q1 / 2)
        p3, q3 = slope(b + dt * p2 / 2, c + dt * q2 / 2)
        p4, q4 = slope(b + dt * p3, c + dt * q3)
        b += dt * (p1 + 2 * p2 + 2 * p3 + p4) / 6
        c += dt * (q1 + 2 * q2 + 2 * q3 + q4) / 6
        out.append(((i + 1) * dt, 1 - b - c, b, c))
    return out


# ---------------------------------------------------------------------------------------------- the numbers of the text
assert [round(half(t), d) for t, d in ((700, 1), (800, 2), (850, 2), (900, 2))] == [6.1, 0.27, 0.07, 0.02]
assert [round(100 * (1 - math.exp(-rate(850) * t))) for t in (0.1, 0.2, 0.4)] == [64, 87, 98]

YIELDS = {                                                              # by mass, percent of the feed, doechemicals2000, page 53
    "ethane": {"ethene": 76, "propene": 3, "C4": 2, "hydrogen": 9, "methane": 6}, "propane": {"ethene": 42, "propene": 16, "C4": 5, "hydrogen": 2, "methane": 28},
    "naphtha": {"ethene": 31, "propene": 16, "C4": 9, "hydrogen": 2, "methane": 17}, "gas oil": {"ethene": 23, "propene": 14, "C4": 9, "hydrogen": 1, "methane": 11}}
HEPTANE = {                                                             # petru2023, Table 2, 820 °C, percent by mass: (about 0.1 s, about 0.2 s)
    "ethene": (56.3, 61.3), "propene": (14.1, 12.7), "methane": (9.1, 12.0), "butadiene": (4.2, 3.9), "benzene": (0.7, 1.1), "heptane left": (5.6, 1.5)}
CYCLOHEXANE = {"ethene": (23.2, 29.3), "propene": (4.0, 4.6), "methane": (1.7, 2.5), "butadiene": (20.5, 22.9), "benzene": (2.4, 4.1), "left": (40.7, 27.7)}
BOIL = {"hydrogen": -253.0, "methane": -161.5, "ethene": -103.7, "ethane": -88.6, "propene": -47.6, "propane": -42.1, "butane": -0.5}
BTU = 2.326e-3                                                          # GJ/t for one Btu/lb

__all__ = [*_all, "A1", "BOIL", "BTU", "CYCLOHEXANE", "E1", "FEED", "FULL", "GAS", "GOOD", "HEPTANE", "R", "ROOT", "SOOT", "STEAM", "YIELDS", "constant", "ethane", "figure",
           "half", "math", "molar", "rate", "run", "soot_rate", "standard", "turning"]
