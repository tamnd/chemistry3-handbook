"""Shared by the figures of B2, Chapter 1: the heats of burning, the sums that the text prints, and a few drawings.

The heats come from data/B2/heats-of-fuels. The functions assert the numbers of the text, so a change of one of them stops the figures.
"""

import csv
import math
from pathlib import Path

from _b2 import CARBON, GREY, RIGHT, STRUT, WRONG, cross, hook, page
from _b2_plot import FINE, INK, Plot, card, number, rect, words
from chb.figlib import BACK, FILL, FULL, figure, tint

NARROW, LESS = 4.77, 5.035                # nine tenths of the page, and 95 percent
SUGAR, FAT, PROTEIN, ALCOHOL, HEAT = "#A16207", "#334155", "#0E7490", "#7C8794", "#BE123C"
WATER = "#60A5FA"

with open(Path(__file__).parents[2] / "data/B2/heats-of-fuels/extract/fuels.csv", encoding="utf-8") as f:
    ROWS = {r["substance"]: (float(r["heat_kJ_per_mol"]), float(r["molar_mass_g_per_mol"])) for r in csv.DictReader(f)}
O2 = {"glucose": 6, "palmitic acid": 23, "ethanol": 3, "alanine": 3.75}
CO2 = {"glucose": 6, "palmitic acid": 16, "ethanol": 2, "alanine": 3}
A, B = 468, 434                           # kJ for a mole of oxygen: glucose and palmitic acid


def per_gram(name):
    h, m = ROWS[name]
    return h / m


def near(x, y, digits):
    assert round(x, digits) == y, (x, y)


for _name, _value in (("glucose", 15.6), ("palmitic acid", 38.9), ("ethanol", 29.7), ("alanine", 18.2)):
    near(per_gram(_name), _value, 1)
for _name, _value in (("glucose", 468), ("palmitic acid", 434), ("ethanol", 456), ("alanine", 432)):
    assert abs(ROWS[_name][0] / O2[_name] - _value) <= 0.5
near((ROWS["alanine"][0] - ROWS["urea"][0] / 2) / 89.09, 14.6, 1)
near(10e6 / 86400, 116, 0)
near(10000 / 460, 21.7, 1)
near(0.85 * 10000 / 460, 18.5, 1)
near(8 * 80 + 13 * 110 + 3 * 236, 2778, 0)


def model(c, x, y, said="invented", pos="left"):
    words(c, x, y, said, GREY, pos=pos)


def nut(c, x, y, r=0.42, turn=20):
    """A nut: an almond with a few lines."""
    t = math.radians(turn)

    def at(u, v):
        return x + u * math.cos(t) - v * math.sin(t), y + u * math.sin(t) + v * math.cos(t)

    pts = []
    for k in range(48):
        a = 2 * math.pi * k / 48
        s = 0.62 * (1 - 0.28 * math.cos(a))
        pts.append(at(r * math.cos(a), r * s * math.sin(a)))
    c.polygon(pts, fill="#C68642", color="#7A4A17", width=1.1)
    for v in (-0.22, 0.0, 0.22):
        c.path([at(r * u, r * (v + 0.05 * math.cos(3 * u))) for u in (-0.62, -0.3, 0.0, 0.3, 0.6)], color="#7A4A17", width=0.6)


def flame(c, x, y, h=0.9):
    """A flame with its foot at (x, y)."""
    for k, ink in ((1.0, "#F59E0B"), (0.55, "#FDE68A")):
        pts = []
        for j in range(41):
            u = j / 40
            w = 0.36 * h * k * math.sin(math.pi * u) ** 0.8 * (1 - 0.45 * u)
            pts.append((x - w, y + h * k * u))
        for j in range(40, -1, -1):
            u = j / 40
            w = 0.36 * h * k * math.sin(math.pi * u) ** 0.8 * (1 - 0.45 * u)
            pts.append((x + w, y + h * k * u))
        c.polygon(pts, fill=ink, color=None)


def bars(c, x, y, w, h, fill, said="", above=True, width=0.7):
    """One upright bar with its foot at (x, y)."""
    rect(c, x - w / 2, y, x + w / 2, y + h, tint(fill, 0.35), fill, width)
    if said:
        words(c, x, y + h + 0.24 if above else y + h / 2, said)


def lying(c, x0, y, length, h, fill, said="", ink=INK):
    """One bar that lies, with its left end at x0 and its middle at the height y."""
    rect(c, x0, y - h / 2, x0 + length, y + h / 2, tint(fill, 0.35), fill, 0.7)
    if said:
        words(c, x0 + length + 0.12, y, said, ink, pos="right")
