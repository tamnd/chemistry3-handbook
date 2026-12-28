"""Shared by the figures of T3, Chapter 6: the account of one kilogram in megajoules, bars of heat and of current, a vessel with a stirrer,
small squares of water, and the grid of one day.

Each number is computed here, and an `assert` compares it with the text. Heat is red and electricity is blue.
"""

import csv
import math
from itertools import pairwise
from pathlib import Path

from _t3 import ENERGY, GREY, MASS, WATER, words
from _t3_02 import axis, clock, graph, person, rect, room
from chb.figlib import BACK, FILL, LABEL, MAIN, MARK, tint

STEAM = 2.59                                  # MJ, from water of 20 °C to steam of 100 °C (IAPWS, in the text)
CP = 4.18e-3                                  # MJ for one kilogram and one degree
HC = 119627                                   # kJ nm for one mole of photons
FARADAY = 96485


# ---------------------------------------------------------------------------------------------- numbers of the text
def dry(w):
    """MJ that boil all of the water away from one kilogram of product with the share w."""
    return STEAM * (1 - w) / w


def stir(hours, w):
    """MJ for a stirrer with one watt for each kilogram of mixture."""
    return 0.0036 * hours / w


def warm(degrees, w):
    """MJ to warm the mixture that holds one kilogram of product."""
    return CP * degrees / w


assert [round(dry(w), 1) for w in (0.02, 0.05, 0.1, 0.2, 0.5)] == [126.9, 49.2, 23.3, 10.4, 2.6]
assert round(warm(30, 0.1), 2) == 1.25 and round(stir(8, 0.1), 2) == 0.29 and round(dry(0.1) - dry(0.5), 1) == 20.7
assert round(stir(48, 0.02), 1) == 8.6 and round(warm(130, 0.2), 1) == 2.7 and round(stir(0.5, 0.2), 3) == 0.009
assert round(dry(0.02) + stir(48, 0.02)) == 136 and round(dry(0.2) + warm(130, 0.2) + stir(0.5, 0.2), 1) == 13.1
TIE = (stir(48, 1) + STEAM) / (13.086 + STEAM)
assert round(TIE, 3) == 0.176


def slower(hill, celsius):
    """How many times as fast a reaction with this hill in kJ/mol runs, compared with 20 °C."""
    return math.exp(hill * 1000 / 8.314 * (1 / 293.15 - 1 / (celsius + 273.15)))


assert round(48 / slower(50, 50), 1) == 7.1 and round(48 / slower(80, 50), 1) == 2.3
assert round(48 / slower(50, 80), 1) == 1.5 and round(60 * 48 / slower(80, 80)) == 11


def lamp(phi, share):
    """kWh of current for one kilogram of a product with 150 g/mol, with light of 450 nm."""
    return HC / (450 * phi * share * 150) / 3.6


assert [round(lamp(p, 0.5), 2) for p in (1, 0.1, 0.01)] == [0.98, 9.85, 98.46] and round(lamp(0.1, 0.7), 1) == 7.0 and round(lamp(0.2, 0.5), 1) == 4.9

GRIDS = [("upstate New York", 0.110), ("United Kingdom", 0.177), ("Puerto Rico", 0.702)]            # kg of CO2e for one kWh, 2023
assert [round(5 * k, 2) for _, k in GRIDS] == [0.55, 0.89, 3.51]
GAS = 0.215                                   # kg for one kWh of heat from a gas boiler with 85 percent


def day():
    """Grams for one kilowatt hour in the 48 half hours of 17 November 2025."""
    path = Path(__file__).resolve().parents[2] / "data/T3/grid-day/extract/half-hours-2025-11-17.csv"
    with path.open(encoding="utf-8") as f:
        v = [float(r["g_co2_per_kwh"]) for r in csv.DictReader(f)]
    if len(v) != 48 or v[8] != 48 or v[39] != 215 or round(sum(v) / 48) != 141:
        raise ValueError("the day in data/T3/grid-day is not the day of the text")
    return v


# ---------------------------------------------------------------------------------------------- bars
def bar(c, x, y, mj, per_cm, h=0.5, kind="heat", k=0.45):
    """A lying bar of `mj` megajoules from x to the right, with its middle at y. Gives its right end."""
    ink = {"heat": ENERGY, "current": WATER, "grey": GREY}[kind]
    x1 = x + mj / per_cm
    rect(c, x, y - h / 2, x1, y + h / 2, ink, ink, k, 0.7)
    return x1


def key(c, x, y, heat="heat", current="current"):
    """The two colours of the bars and their words, from x to the right."""
    for ink, t, dx in ((ENERGY, heat, 0), (WATER, current, 0.75 + 0.19 * len(heat))):
        rect(c, x + dx, y - 0.14, x + dx + 0.28, y + 0.14, ink, ink, 0.45, 0.7)
        words(c, x + dx + 0.32, y, t, pos="right", colour=GREY)


# ---------------------------------------------------------------------------------------------- things
def vessel(c, x, y, w, h, level=0.7, colour=WATER, blade=True, k=0.72, motor=True):
    """A vessel with a liquid and a stirrer, with the middle of its floor at (x, y)."""
    a, r = w / 2, min(w, h) * 0.16
    foot = [(x - a, y + h), (x - a, y + r), (x - a + 0.3 * r, y + 0.3 * r), (x - a + r, y), (x + a - r, y), (x + a - 0.3 * r, y + 0.3 * r), (x + a, y + r), (x + a, y + h)]
    top = y + level * h
    c.polygon([(x - a, top), *foot[1:-1], (x + a, top)], fill=tint(colour, k), color=None, layer=BACK)
    c.segment((x - a, top), (x + a, top), color=colour, width=0.9, layer=FILL)
    c.path(foot, color="ink", width=1.5)
    if blade:
        c.segment((x, y + 0.2 * h), (x, y + 1.14 * h), color="ink", width=1.2)
        c.segment((x - 0.27 * w, y + 0.17 * h), (x + 0.27 * w, y + 0.23 * h), color="ink", width=2.2)
        if motor:
            rect(c, x - 0.16 * w, y + 1.14 * h, x + 0.16 * w, y + 1.36 * h, "ink", GREY, 0.75, 1.1)


def molecule(c, x, y, angle=0.0, r=0.15):
    """A molecule of water: a red ball and two small white ones."""
    for s in (1, -1):
        t = math.radians(angle + s * 52)
        c.circle((x + 1.15 * r * math.cos(t), y + 1.15 * r * math.sin(t)), 0.62 * r, fill="#FFFFFF", color="ink", width=0.7, layer=MAIN)
    c.circle((x, y), r, fill=tint("#DC2626", 0.35), color="ink", width=0.8, layer=MARK)


def bend(c, x0, y0, x1, y1, wide, colour, k=0.45):
    """A band with the same width from (x0, y0) to (x1, y1), both the middle of an upright cut."""
    n = 30
    mid = [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * (1 - math.cos(math.pi * i / n)) / 2) for i in range(n + 1)]
    c.polygon([(x, y + wide / 2) for x, y in mid] + [(x, y - wide / 2) for x, y in reversed(mid)], fill=tint(colour, k), color=colour, width=0.5, layer=FILL)


def drop(c, x, y, r=0.2, colour=WATER):
    """A drop of water with the middle of its round part at (x, y)."""
    p = [(x + r * math.cos(math.radians(a)), y + r * math.sin(math.radians(a))) for a in range(150, 391, 12)]
    c.polygon([*p, (x, y + 2.1 * r)], fill=tint(colour, 0.6), color=colour, width=0.8)


def colour_of(nm):
    """A colour of the screen that stands for light of this wavelength. An approximation in straight pieces, good enough for the eye."""
    points = [(400, (110, 0, 180)), (440, (40, 0, 255)), (490, (0, 200, 255)), (510, (0, 220, 60)), (580, (255, 235, 0)), (645, (255, 20, 0)), (700, (170, 0, 0))]
    for (a, p), (b, q) in pairwise(points):
        if nm <= b:
            t = max(0.0, (nm - a) / (b - a))
            return "#" + "".join(f"{round(u + t * (v - u)):02X}" for u, v in zip(p, q, strict=True))
    return "#AA0000"


__all__ = ["BACK", "CP", "FARADAY", "FILL", "GAS", "GRIDS", "HC", "LABEL", "MAIN", "MARK", "MASS", "STEAM", "TIE", "axis", "bar", "bend", "clock", "colour_of", "day", "drop", "dry", "graph",
           "key", "lamp", "molecule", "person", "rect", "room", "slower", "stir", "vessel", "warm"]
