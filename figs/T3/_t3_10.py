"""The numbers of T3, Chapter 10, and a frame for its graphs. The factors come from `_t3_numbers`, the grids of other places from
data/T3/grid-factors. What is computed is computed here, and an `assert` compares it with the words of the chapter.
"""

import math
import random

from _t3 import ENERGY, GREY, MASS, STRUT, WATER, tint, words
from _t3_03 import Paper, bar, dot
from _t3_numbers import CLIMATE, KWH, KWH_FOR_STEEL, LEVERS, LOOP, NEW, OLD, OWN, ROADS, STEEL, STEEL_FOR_KWH, UK, WEEK, road, rounds

GRID = {"United Kingdom": UK["electricity, 1 kWh"], "upstate New York": 0.110, "California": 0.195, "United States": 0.350, "Puerto Rico": 0.702}
# ------------------------------------------------------------------------------------------ the shirt
CLOTH, TURNS, WASH, DRY, WAY = 0.15, 50, 0.12, 0.50, 1000            # kg; washes; kWh for 1 kg; the same in the dryer; km: our
PARTS = ("making the cloth", "50 washes", "50 turns in the dryer", "1000 km by lorry", "the end, in a landfill")


def shirt(grid=GRID["United Kingdom"], turns=TURNS, dried=1.0, line=False):
    """The five parts of the account of one shirt in kg CO2e. dried is the share of the washes that end in the dryer."""
    kg = CLOTH * turns
    return (CLOTH * UK["clothing, new, 1 kg"], kg * WASH * grid, 0.0 if line else kg * DRY * dried * grid, CLOTH / 1000 * WAY * UK["lorry, 1 t over 1 km"],
            CLOTH * UK["clothing in a landfill, 1 kg"])


SHIRT = shirt()
assert [round(x, 3) for x in SHIRT] == [3.346, 0.159, 0.664, 0.015, 0.075] and round(sum(SHIRT), 2) == 4.26
assert round(shirt(GRID["Puerto Rico"])[2], 2) == 2.63 and round(sum(shirt(GRID["Puerto Rico"])), 2) == 6.70


def per_day(days, line=False):
    """kg CO2e for one day of wearing, with a wash after every second day."""
    return sum(shirt(turns=days / 2, line=line)) / days


assert (round(per_day(10), 2), round(per_day(50), 3), round(per_day(100), 3)) == (0.35, 0.077, 0.043)


def draws(n=1000, seed=10):
    """The account of the shirt n times, each time with other inputs that are possible for us. Fixed seed."""
    r, out = random.Random(seed), []
    for _ in range(n):
        cloth = CLOTH * 22.31 * r.uniform(0.7, 1.6)
        kwh = CLOTH * TURNS * (r.uniform(0.07, 0.14) + r.uniform(0, 1) * r.uniform(0.20, 0.65))
        out.append(cloth + kwh * r.uniform(0.13, 0.25) + SHIRT[3] + SHIRT[4])
    return sorted(out)


DRAWS = draws()
assert (round(DRAWS[50], 1), round(DRAWS[500], 1), round(DRAWS[949], 1)) == (3.0, 4.4, 5.8)
# ------------------------------------------------------------------------------------------ small examples, our numbers
PAINT = {"A": (3.0, 2.0, 5), "B": (2.0, 3.0, 10)}                    # kg for the wall, kg CO2e for 1 kg, years that it lasts
TOWEL = {"paper": 4 * UK["paper, new, 1 kg"], "warm air": 1.5 * 20 / 3600 * 1000 * GRID["United Kingdom"], "cloth": 0.1 * UK["clothing, new, 1 kg"] + 0.1 * WASH * 1000 * GRID["United Kingdom"] / 10}
assert [round(v, 1) for v in TOWEL.values()] == [5.4, 1.5, 2.4]      # grams of CO2e for one pair of hands
GWP = {"CO2": 1, "CH4": 28, "N2O": 265}
GASES = {"P": {"CO2": 2.0, "CH4": 0.100, "N2O": 0.004}, "R": {"CO2": 4.5, "CH4": 0.010, "N2O": 0.002}}


def footprint(name, gwp=GWP):
    return sum(m * gwp[g] for g, m in GASES[name].items())


assert (round(footprint("P"), 2), round(footprint("R"), 2)) == (5.86, 5.31)
SIZES = [20 * 0.8 ** k * 1.0 for k in range(40)]
SIZES = [100 * s / sum(SIZES) for s in SIZES]                        # 40 invented inputs in percent of the mass
SMALL = [s for s in SIZES if s < 1]
assert len(SMALL) == 26 and round(sum(SMALL), 1) == 4.4
CLIMATE_LOOP = (0.4, 1.6, 0.1)                                     # kg CO2e for 1 kWh, 1 kg of steel and one product in the workshop
assert round(CLIMATE_LOOP[0] * LOOP[0] + CLIMATE_LOOP[1] * LOOP[1] + CLIMATE_LOOP[2], 2) == 3.26
CHANGES = {"factor of new cloth": SHIRT[0], "factor of the grid": SHIRT[1] + SHIRT[2], "kWh in the dryer": SHIRT[2], "kWh in the washing": SHIRT[1], "factor of the landfill": SHIRT[4], "km by lorry": SHIRT[3]}   # how much of the sum grows with each input
LEVER = (("P", 6.0, 5), ("Q", 2.0, 60), ("R", 1.5, 10), ("S", 0.5, 50))   # invented: kg CO2e, and how well it is known in percent
JAM = (("fruit", 0.4), ("cooking", 0.3), ("glass", 0.5), ("shop", 0.2), ("fridge", 0.6), ("end", 0.1))
EDITIONS = {"electricity, 1 kWh": (0.23314, 0.20705, 0.177, 0.13096), "glass, new, 1 kg": (0.843, 1.4028, 1.4028, 1.4028)}


# ------------------------------------------------------------------------------------------ small drawings, with the middle at (x, y)
def tee(c, x, y, s=1.0, colour=MASS, width=1.2):
    """A T-shirt, about 2 s wide and 1.9 s high."""
    half = [(0.28, 0.9), (0.55, 0.9), (1.0, 0.5), (0.75, 0.12), (0.55, 0.3), (0.55, -0.95)]
    pts = [(x + s * a, y + s * b) for a, b in half] + [(x - s * a, y + s * b) for a, b in reversed(half)]
    c.polygon(pts + [(x - 0.15 * s, y + 0.72 * s), (x + 0.15 * s, y + 0.72 * s)], fill=tint(colour, 0.75), color=colour, width=width)


def drum(c, x, y, s=1.0, colour=GREY, waves=False):
    """A washing machine, and with waves a dryer. About 1.7 s wide and 2 s high."""
    c.rounded_rect(x - 0.85 * s, y - s, x + 0.85 * s, y + s, 0.08, fill=tint(colour, 0.9), color=colour, width=1.1)
    c.segment((x - 0.85 * s, y + 0.62 * s), (x + 0.85 * s, y + 0.62 * s), color=colour, width=0.8)
    c.circle((x, y - 0.18 * s), 0.6 * s, fill="white", color=colour, width=1.4)
    c.circle((x - 0.6 * s, y + 0.81 * s), 0.07 * s, fill=colour, color=colour, width=0.5)
    if waves:
        for k in (-1, 0, 1):
            c.path([(x + (0.22 * k + 0.05 * math.sin(4 * t)) * s, y + (-0.5 + 0.62 * t) * s) for t in [i / 12 for i in range(13)]], color=ENERGY, width=1.1)
    else:
        c.path([(x + 0.56 * s * t, y + (-0.25 + 0.05 * math.sin(9 * t)) * s) for t in [-1 + i / 12 for i in range(25)]], color=WATER, width=1.3)


def boat(c, x, y, s=1.0):
    c.polygon([(x - 1.1 * s, y), (x + 1.2 * s, y), (x + 0.95 * s, y - 0.4 * s), (x - 0.95 * s, y - 0.4 * s)], fill=tint(GREY, 0.7), color=GREY, width=0.9)
    for i in range(4):
        c.polygon([(x + (-0.75 + 0.38 * i) * s, y), (x + (-0.41 + 0.38 * i) * s, y), (x + (-0.41 + 0.38 * i) * s, y + (0.3 + 0.26 * (i % 2)) * s), (x + (-0.75 + 0.38 * i) * s, y + (0.3 + 0.26 * (i % 2)) * s)],
                  fill=tint(MASS, 0.6), color=MASS, width=0.7)
    c.path([(x + 1.3 * s * t, y + (-0.45 + 0.05 * math.sin(12 * t)) * s) for t in [-1 + i / 20 for i in range(41)]], color=WATER, width=1.2)


def lorry(c, x, y, s=1.0, colour=GREY):
    c.polygon([(x - 1.0 * s, y - 0.3 * s), (x + 0.45 * s, y - 0.3 * s), (x + 0.45 * s, y + 0.55 * s), (x - 1.0 * s, y + 0.55 * s)], fill=tint(colour, 0.8), color=colour, width=0.9)
    c.polygon([(x + 0.5 * s, y - 0.3 * s), (x + 1.05 * s, y - 0.3 * s), (x + 1.05 * s, y + 0.05 * s), (x + 0.85 * s, y + 0.32 * s), (x + 0.5 * s, y + 0.32 * s)], fill="white", color=colour, width=0.9)
    for k in (-0.65, 0.05, 0.78):
        c.circle((x + k * s, y - 0.33 * s), 0.15 * s, fill="white", color=colour, width=1.2)


def cotton(c, x, y, s=1.0):
    """Three plants with bolls."""
    for k in (-0.65, 0, 0.65):
        c.segment((x + k * s, y - 0.75 * s), (x + k * s, y + 0.35 * s), color=GREY, width=1.0)
        for a, b in ((-0.17, 0.2), (0.17, 0.0), (0, 0.45)):
            c.circle((x + (k + a) * s, y + b * s), 0.13 * s, fill="white", color=GREY, width=0.9)
    c.segment((x - 1.0 * s, y - 0.75 * s), (x + 1.0 * s, y - 0.75 * s), color=GREY, width=1.2)


def mill(c, x, y, s=1.0):
    """A hall with a saw roof."""
    pts = [(-1.0, -0.75), (1.0, -0.75), (1.0, 0.15), (0.35, 0.6), (0.35, 0.15), (-0.33, 0.6), (-0.33, 0.15), (-1.0, 0.6)]
    c.polygon([(x + a * s, y + b * s) for a, b in pts], fill=tint(GREY, 0.88), color=GREY, width=1.0)
    for k in (-0.6, 0.0, 0.6):
        c.polygon([(x + (k - 0.14) * s, y - 0.5 * s), (x + (k + 0.14) * s, y - 0.5 * s), (x + (k + 0.14) * s, y - 0.2 * s), (x + (k - 0.14) * s, y - 0.2 * s)], fill="white", color=GREY, width=0.7)


def peg_line(c, x0, x1, y):
    """A clothes line between two poles."""
    for x in (x0, x1):
        c.segment((x, y - 2.6), (x, y + 0.2), width=1.6, color=GREY)
    c.path([(x0 + (x1 - x0) * t, y - 0.35 * 4 * t * (1 - t) * 0.5) for t in [i / 16 for i in range(17)]], color=GREY, width=1.0)


__all__ = ["boat", "cotton", "drum", "lorry", "mill", "peg_line", "tee", "CHANGES", "CLIMATE", "CLIMATE_LOOP", "CLOTH", "DRAWS", "DRY", "EDITIONS", "GASES", "GREY", "GRID", "GWP", "JAM", "KWH", "KWH_FOR_STEEL", "LEVER", "LEVERS", "LOOP", "NEW", "OLD", "OWN", "PAINT", "PARTS", "Paper", "ROADS", "SHIRT", "SIZES",
           "SMALL", "STEEL", "STEEL_FOR_KWH", "STRUT", "TOWEL", "TURNS", "UK", "WASH", "WEEK", "bar", "dot", "footprint", "per_day", "road", "rounds", "shirt", "tint", "words"]
