"""Shared by the figures of E1, Chapter 7: the glass, the heap of powder, the ions of baking soda, the bubbles in a
batter, the slice of a cake, and the numbers of the chapter with their checks.

Baking soda is blue, because its ion has a minus. The acid is red, because the hydrogen ion has a plus. Starch and other
solids are grey. Gas is white. Dough and batter are pale brown.
"""

import math
import random

from _e1 import MINUS, PLUS, SOLID, WATER

from chb.figlib import BACK, FILL, tint
from chb.figlib import chem as ch
from chb.figlib import physics as ph
from chb.figlib.particles import Vessel
from chb.figlib.tikz import MARK

BASE, ACID, STARCH = MINUS, PLUS, SOLID
DOUGH, CRUST = "#C98A3C", "#8A4B12"

# ------------------------------------------------------------------------------------------------- the numbers
R, ATM, WARM = 8.314462618, 101.325, 298.15                          # J/(mol K), kPa, K
M = {"NaHCO3": 84.007, "Na2CO3": 105.988, "CO2": 44.009, "KC4H5O6": 188.177, "citric acid": 192.123, "C6H12O6": 180.156}
MOLAR = R * WARM / ATM                                               # L/mol at 25 °C and the pressure at sea level
assert round(MOLAR, 2) == 24.47
SPOON = 5.0                                                          # g of baking soda
N_SPOON = SPOON / M["NaHCO3"]
assert round(N_SPOON, 4) == 0.0595 and round(N_SPOON * MOLAR, 2) == 1.46 and round(N_SPOON * M["CO2"], 2) == 2.62
TARTAR = N_SPOON * M["KC4H5O6"]                                      # g of cream of tartar for the spoon
CITRIC = N_SPOON * M["citric acid"] / 3
assert round(TARTAR, 1) == 11.2 and round(CITRIC, 2) == 3.81


def gas(soda, acid_units):
    """The litres of carbon dioxide at 25 °C from `soda` grams of baking soda and `acid_units` moles of hydrogen ions."""
    return min(soda / M["NaHCO3"], acid_units) * MOLAR


T_C, P_C = 647.096, 22.064e3                                         # K and kPa, the formula of iapws1992
WAGNER = ((-7.85951783, 1), (1.84408259, 1.5), (-11.7866497, 3), (22.6807411, 3.5), (-15.9618719, 4), (1.80122502, 7.5))


def vapour(t):
    """The vapour pressure of water in kPa at t in kelvin."""
    return P_C * math.exp(T_C / t * sum(a * (1 - t / T_C) ** x for a, x in WAGNER))


assert round(vapour(298.15), 2) == 3.17 and round(vapour(373.15), 1) == 101.4


def swollen(celsius):
    """One litre of gas with wet walls at 25 °C: its volume at the temperature `celsius`, and the share of the dry gas."""
    t = celsius + 273.15
    whole = t / WARM * (ATM - vapour(WARM)) / (ATM - vapour(t))
    return whole, whole * (ATM - vapour(t)) / ATM


assert round(swollen(70)[0], 1) == 1.6 and round(swollen(95)[0], 1) == 7.3 and round(368.15 / WARM, 2) == 1.23

N_SUGAR = 5.0 / M["C6H12O6"]                                         # mol of glucose in 5 g
assert round(2 * N_SUGAR, 4) == 0.0555 and round(2 * N_SUGAR * MOLAR, 2) == 1.36 and round(2 * N_SUGAR * M["CO2"], 2) == 2.44

COLD, BEST, END = 2.8, 40.0, 52.0                                    # °C: yeast stops, makes the most gas, dies (salvado2011, chiotellis2003, channaiah2016)


def speed(t):
    """How fast yeast makes gas at t °C, with 1 at the best temperature: the curve with three cardinal temperatures."""
    if not COLD < t < END:
        return 0.0
    a, b = BEST - COLD, BEST - END
    return (t - END) * (t - COLD) ** 2 / (a * (a * (t - BEST) - b * (BEST + COLD - 2 * t)))


def rise(hours, t):
    """The rise of the model dough in cm: at most 9 cm, and 4 cm after one hour at 30 °C."""
    return 9 * (1 - math.exp(math.log(1 - 4 / 9) * (hours * speed(t) / speed(30)) ** 1.15))


assert speed(BEST) == 1 and round(speed(20) / speed(30), 2) == 0.47
assert round(rise(1, 30), 1) == 4.0 and round(rise(1, 20), 1) == 2.0 and round(rise(1, 40), 1) == 5.0
assert 2.0 < speed(30) / speed(20) < 2.2                             # the cool dough needs a bit more than two hours

# -------------------------------------------------------------------------------------------------- the particles
O = 0.78
BICARBONATE = [("C", 0, 0), ("O", 0, O), ("O", -0.866 * O, -0.5 * O), ("O", 0.866 * O, -0.5 * O), ("H", 0.866 * O + 0.62, -0.5 * O + 0.24)]
SHAPES = {"HCO3-": BICARBONATE}


def swim(c, box, contents, r=0.3, seed=1, gap=0.16):
    """Ions and molecules in water, on a pale blue ground."""
    c.path([box[:2], (box[2], box[1]), box[2:], (box[0], box[3])], closed=True, color=WATER, width=0.7, fill=tint(WATER, 0.88), layer=BACK)
    ch.fill(c, Vessel(box), contents, r=r, seed=seed, shapes=SHAPES, gap=gap)


def oval(x, y, a, b, n=48):
    """The points of an oval with the half axes a and b."""
    return [(x + a * math.cos(2 * math.pi * i / n), y + b * math.sin(2 * math.pi * i / n)) for i in range(n)]


def unit(c, x, y, r=0.3, colour=STARCH, k=0.7):
    """One glucose unit as a six-sided tile."""
    c.path([(x + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i))) for i in range(6)], closed=True, color=colour, width=0.9,
           fill=tint(colour, k), layer=FILL)


def chain(c, x, y, n, r=0.3, colour=STARCH):
    """A chain of n glucose units with its first unit at (x, y). Gives the middles of the units."""
    step = 2.35 * r
    c.segment((x, y), (x + step * (n - 1), y), color=colour, width=1.4, layer=BACK)
    for i in range(n):
        unit(c, x + step * i, y, r, colour)
    return [(x + step * i, y) for i in range(n)]


# --------------------------------------------------------------------------------------------------- the kitchen
def page(c, width, height, foot=0.0):
    """The canvas in centimetres, with x from 0 and y from `foot`. The sizes are those of the figure in inches."""
    c.view(0, 2.54 * width, foot, foot + 2.54 * height)


def pointer(c, at, end, words, pos="right"):
    """A line from a place in a photograph to its words. A white line under it keeps it to be seen on a dark ground."""
    c.segment(at, end, color="white", width=2.0, layer=MARK)
    c.segment(at, end, width=0.7, layer=MARK)
    c.point(at, r=1.5)
    c.text(end, words, pos=pos, gap=2)


def dough(c, x, y, w, h, level, n=20, seed=1, r=(0.04, 0.12)):
    """A straight open glass with a dough in it, the middle of its foot at (x, y)."""
    a, b = x - w / 2, x + w / 2
    top = [(a + w * t / 12, y + level + 0.07 * w * math.sin(math.pi * t / 12)) for t in range(13)]
    c.path([(a, y), (b, y), *top[::-1]], closed=True, color=CRUST, width=0.7, fill=tint(DOUGH, 0.62), layer=BACK)
    bubbles(c, lambda p, q, s: a + s + 0.05 < p < b - s - 0.05 and y + s + 0.05 < q < y + level - s, (a, y, b, y + level), n, r, seed, colour=CRUST)
    c.path([(a - 0.05, y + h), (a, y + h - 0.06), (a, y), (b, y), (b, y + h - 0.06), (b + 0.05, y + h)], width=1.2)


def bubbles(c, inside, box, n, r=(0.05, 0.14), seed=1, colour="muted", tries=4000, layer=FILL):
    """White bubbles that do not touch each other, in the part of the box where inside(x, y, radius) holds."""
    rnd, put = random.Random(seed), []
    for _ in range(tries):
        if len(put) == n:
            break
        q = r[0] + (r[1] - r[0]) * rnd.random() ** 2
        x, y = box[0] + (box[2] - box[0]) * rnd.random(), box[1] + (box[3] - box[1]) * rnd.random()
        if inside(x, y, q) and all(math.hypot(x - a, y - b) > q + s + 0.02 for a, b, s in put):
            put.append((x, y, q))
            c.circle((x, y), q, n=32, color=colour, width=0.45, fill="white", layer=layer)
    return put


def glass(c, x, y, w, h, level, colour=WATER, k=0.84, foam=0.0, n=0, seed=1):
    """A straight open glass with the middle of its foot at (x, y). level and foam are heights in cm."""
    a, b = x - w / 2, x + w / 2
    if level:
        c.path([(a, y), (b, y), (b, y + level), (a, y + level)], closed=True, color=None, fill=tint(colour, k), layer=BACK)
        c.segment((a, y + level), (b, y + level), color=colour, width=0.8)
    if foam:
        bubbles(c, lambda p, q, r: a + r < p < b - r and y + level + 0.4 * r < q < y + level + foam - r, (a, y + level, b, y + level + foam),
                400, (0.05, 0.13), seed)
    if n:
        bubbles(c, lambda p, q, r: a + r + 0.04 < p < b - r - 0.04 and y + r + 0.05 < q < y + level - r, (a, y, b, y + level), n, (0.03, 0.08), seed + 5)
    c.path([(a - 0.05, y + h), (a, y + h - 0.06), (a, y), (b, y), (b, y + h - 0.06), (b + 0.05, y + h)], width=1.2)


def heap(c, x, y, w, h, colour, k=0.82, seed=1):
    """A heap of powder with the middle of its foot at (x, y)."""
    pts = [(x - w / 2 + w * i / 24, y + h * math.exp(-((i - 12) / 6.2) ** 2) - 0.02) for i in range(25)]
    c.path([*pts, (x + w / 2, y), (x - w / 2, y)], closed=True, color=colour, width=0.9, fill=tint(colour, k), layer=FILL)
    rnd = random.Random(seed)
    for _ in range(40):
        i = rnd.uniform(3, 21)
        px, top = x - w / 2 + w * i / 24, h * math.exp(-((i - 12) / 6.2) ** 2)
        c.circle((px, y + 0.06 + (top - 0.16) * rnd.random()), 0.018, n=10, color=colour, fill=colour, width=0.2)


def slice_of_cake(c, x, y, w, h, crumb=DOUGH, k=0.6, crust=CRUST, thick=2.4, n=60, r=(0.04, 0.13), seed=1, dent=0.0):
    """A cake cut through, with its lower left corner at (x, y). dent is how deep the top has fallen."""
    top = [(x + w * t / 20, y + h * (0.86 + 0.14 * math.sin(math.pi * t / 20)) - dent * math.exp(-((t - 10) / 4.2) ** 2)) for t in range(21)]
    c.path([(x, y), *top, (x + w, y)], closed=True, color=crust, width=thick, fill=tint(crumb, k), layer=FILL)

    def inside(p, q, s):
        t = (p - x) / w * 20
        roof = y + h * (0.86 + 0.14 * math.sin(math.pi * max(0, min(20, t)) / 20)) - dent * math.exp(-((t - 10) / 4.2) ** 2)
        return x + s + 0.08 < p < x + w - s - 0.08 and y + s + 0.08 < q < roof - s - 0.1

    bubbles(c, inside, (x, y, x + w, y + h), n, r, seed, colour=crust)


__all__ = ["ACID", "ATM", "BASE", "BEST", "CITRIC", "COLD", "CRUST", "DOUGH", "END", "MOLAR", "N_SPOON", "SHAPES", "SPOON", "STARCH", "TARTAR", "WATER",
           "M", "Vessel", "bubbles", "chain", "dough", "gas", "glass", "heap", "oval", "page", "ph", "pointer", "rise", "slice_of_cake", "speed", "swim",
           "swollen", "unit", "vapour"]
