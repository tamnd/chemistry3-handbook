"""Shared by the figures of T4, Chapter 13: the numbers of the chapter, and small drawings of plants, pipes and tags. What can be
computed is computed here, and an `assert` compares it with the page. No figure shows a size from which one could build."""

import csv
import math
from pathlib import Path

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LABEL, LINE, MAIN, MARK, MASS, RIGHT, ROUND, WRONG, arrow, cross, diamond, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words
from _t4_06 import curve, flame, mark, panel, plot, rect
from _t4_07 import house, works
from _t4_numbers import AMMONIA, BURN_METHANE, NH3, SULFUR_HEAT, molar

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

EQUATION, FIRE, POWER, WATER, STEEL = "#0F6868", "#C2410C", "#1D4ED8", "#1864AB", "#8A94A3"
C_AIR = 298.15

# ------------------------------------------------------------------------------------------ carbon dioxide of a tonne, in tonnes: equation, fire
LIME = molar("CaO")
STONE = molar("CO2") / LIME                                                     # limestone gives it up, whatever heats the kiln
HEAT_LIME = 178.3 / LIME                                                        # GJ for a tonne (I1, eq. ear-burn)
CO2_GAS = molar("CO2") / BURN_METHANE                                           # tonnes for a GJ of heat from methane
SPLIT = {"ammonia": (AMMONIA["co2"], AMMONIA["co2 of a plant"] - AMMONIA["co2"]), "lime": (STONE, 0.206), "cement": (0.561, 0.374), "aluminium": (1.5 * molar("CO2") / (2 * 26.982), 0.0),
         "ethene": (0.0, 1.3), "sulfuric acid": (0.0, 0.0), "chlorine": (0.0, 0.0)}
assert [tuple(round(v, 2) for v in SPLIT[k]) for k in ("ammonia", "lime", "cement", "aluminium")] == [(1.13, 0.41), (0.78, 0.21), (0.56, 0.37), (1.22, 0.0)]
assert round(HEAT_LIME, 2) == 3.18 and round(3.75 * CO2_GAS, 2) == 0.21 and round(molar("CaCO3") / LIME, 2) == 1.78

# ------------------------------------------------------------------------------------------ electricity
HYDROGEN = 3 * molar("H2") / 2 / NH3                                            # tonnes for a tonne of ammonia
GREEN = 50 * HYDROGEN                                                           # MWh, with 50 MWh for a tonne of hydrogen
HELD = AMMONIA["lhv"] / 3.6                                                     # MWh that the ammonia gives when it burns
GAS_ROUTE = AMMONIA["co2 of a plant"]
EVEN = 1000 * GAS_ROUTE / GREEN                                                 # g/kWh at which both routes make as much carbon dioxide
WORLD = 30850                                                                   # TWh of electricity in 2024 (wikipediaworldenergy2026)
assert (round(HYDROGEN, 3), round(GREEN, 2), round(HELD, 2), round(EVEN), round(240 * GREEN, -1)) == (0.178, 8.88, 5.16, 173, 2130)


# ------------------------------------------------------------------------------------------ heat
def useful(celsius):
    """The largest part of the heat at this temperature that can become work, beside a river of 25 °C (P3, eq. one-carnot)."""
    return 1 - C_AIR / (celsius + 273.15)


assert [round(100 * useful(t)) for t in (850, 600, 400, 200, 90, 40)] == [73, 66, 56, 37, 18, 5]
ACID_MW, AMMONIA_MW, SYNTHESIS_MW = 2000 * SULFUR_HEAT * 1000 / 86400, 2000 * 28000 / 86400, 2000 * 46.11 / NH3 * 1000 / 86400
assert (round(ACID_MW), round(AMMONIA_MW), round(SYNTHESIS_MW)) == (125, 648, 63)


# ------------------------------------------------------------------------------------------ money, invented
def gas_cost(price):
    return 400 + GAS_ROUTE * price


def green_cost(current):
    return 250 + GREEN * current


def turning_price(current):
    return (green_cost(current) - 400) / GAS_ROUTE


assert [round(turning_price(e)) for e in (20, 30, 50)] == [18, 76, 191]


def grid():
    """Grams for a kilowatt hour: {(place, year): grams}, from data/T4/grid-carbon."""
    with open(Path(__file__).parents[2] / "data/T4/grid-carbon/extract/grid.csv", encoding="utf-8") as f:
        return {(r["place"], int(r["year"])): float(r["g_co2e_per_kwh"]) for r in csv.DictReader(f)}


# ------------------------------------------------------------------------------------------ drawings
def firm(c, x, y, lines, ink=GREY, w=2.4, h=1.0, fade=0.86):
    """A firm of a cluster as a box with a coloured edge. Gives (x, y, w, h) for `stream`."""
    rect(c, x - w / 2, y - h / 2, x + w / 2, y + h / 2, colour=ink, width=1.4, fill=tint(ink, fade))
    words(c, x, y, lines, line=0.38)
    return x, y, w, h


def tag(c, x, y, text, ink="ink"):
    """A small paper tag on a line, as for a year."""
    w = 0.13 * len(text) + 0.24
    c.rounded_rect(x - w, y - 0.19, x + w, y + 0.19, 0.08, color=ink, width=0.7, fill="#ffffff", layer=MARK)
    c.text((x, y), text, pos="center", color=ink, gap=0, layer=LABEL)


def pipe(c, points, ink=STEEL, r=0.13):
    """A pipe that one sees: a light line inside two dark ones. The points turn at right angles."""
    c.path(points, color="ink", width=2 * r * 28.35 + 1.4)
    c.path(points, color=tint(ink, 0.55), width=2 * r * 28.35)


def bar(c, x0, y0, x1, y1, ink, k=0.45, dash="solid"):
    rect(c, x0, y0, x1, y1, colour=ink, width=1.0, fill=tint(ink, k), dash=dash)


def cloud(c, x, y, s=0.3, ink=GONE):
    for a, b, r in ((-0.9, 0, 0.6), (0, 0.25, 0.8), (0.9, 0, 0.6), (0.1, -0.25, 0.6)):
        c.circle((x + a * s, y + b * s), r * s, color=None, width=0, fill=tint(ink, 0.7), layer=FILL)


__all__ = ["ACID_MW", "AMMONIA_MW", "BACK", "C_AIR", "CO2_GAS", "ENERGY", "EQUATION", "EVEN", "FILL", "FIRE", "FULL", "GAS_ROUTE", "GONE", "GREEN", "GREY", "HEAT_LIME", "HELD", "HYDROGEN", "LABEL", "LINE",
           "MAIN", "MARK", "MASS", "POWER", "RIGHT", "ROUND", "SPLIT", "STEEL", "STONE", "SYNTHESIS_MW", "WATER", "WORLD", "WRONG", "arrow", "bar", "cloud", "cross", "curve", "diamond", "dot",
           "dotted_box", "figure", "firm", "flame", "gas_cost", "green_cost", "grid", "hook", "house", "mark", "math", "molar", "page", "panel", "pipe", "plot", "pt", "rect", "says", "stream", "tag",
           "tint", "tonne", "turning_price", "unit", "useful", "words", "works"]
