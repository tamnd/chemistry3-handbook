"""The numbers and the small drawings of T3, Chapter 5: carriers and what they leave, turns and grams, the past of a crumb of metal,
and the two heaps. Every number of the chapter that can be computed is computed here.

    grams(106.42, 150, 1000)       0.71 g of palladium for 1 kg of product
    road(c, [(1, 2), (3, 5), (6, 1)])     a smooth line over the hills
"""

import math

from _t3 import GONE, GREY, MASS, ROUND, STRUT, WATER, tint
from _t3_03 import Paper, bar, dot
from _t3_04 import beside, glass, liquid
from _t3_numbers import molar

# ------------------------------------------------------------------------------------------------ one alcohol, three carriers
START, END = molar("C8H10O"), molar("C8H8O")
SALT_CR = 2 * 51.996 + 3 * 96.06
H2O = molar("H2O")
BY_SALT, BY_WATER = SALT_CR / (3 * END), 6 * H2O / (3 * END)           # chromium: kg of salt and of water for 1 kg of product
PEROXIDE, OXYGEN = 2 * H2O / END, H2O / END
assert [round(v, 2) for v in (BY_SALT, BY_WATER, BY_SALT + BY_WATER, PEROXIDE, OXYGEN)] == [1.09, 0.30, 1.39, 0.30, 0.15]
PAIR = 1000 * (START - END) / END                                      # g of hydrogen for 1 kg
SLEDGE = 1000 * (2 * (51.996 + 3 * 15.999) + 3 * 98.07) / (3 * END)
assert (round(PAIR), round(SLEDGE)) == (17, 1371)
# grams of the reagent for one mole of product (one pair of electrons), what it is, what one wants, what is left
BIRTH = [
    ("CrO₃", 66.7, "electrons away", "a salt of chromium"), ("MnO₂", 86.9, "electrons away", "a salt of manganese"), ("H₂O₂", 34.0, "electrons away", "water"),
    ("O₂", 16.0, "electrons away", "water, or nothing"), ("Zn", 65.4, "electrons", "a salt of zinc"), ("Fe", 41.9, "electrons", "an oxide of iron"),
    ("NaBH₄", 9.46, "hydrogen", "a salt of boron"), ("H₂", 2.02, "hydrogen", "nothing"),
]
assert [round(v, 1) for v in (2 / 3 * 99.99, 86.94, 34.01, 16.0, 65.38, 0.75 * 55.85, 37.83 / 4)] == [66.7, 86.9, 34.0, 16.0, 65.4, 41.9, 9.5]

# ------------------------------------------------------------------------------------------------ turns and grams
PD = 106.42


def grams(metal, product, ton):
    """Grams of metal for one kilogram of product."""
    return 1000 * metal / (product * ton)


assert [float(f"{grams(PD, 150, t):.2g}") for t in (10, 100, 1000, 10000)] == [71, 7.1, 0.71, 0.071]


def half(loss):
    """Batches until one half works, when each batch takes the share loss."""
    return math.log(0.5) / math.log(1 - loss)


assert (round(half(0.01)), round(half(0.05), 1), round(half(0.03), 1)) == (69, 13.5, 22.8)
ROCK, CO2 = 200, 3.880                                                 # kg of rock for 1 g (zientek2017, equal shares), kg CO2e for 1 g (nuss2014)
CRUMB = grams(PD, 150, 1000)
assert (round(CRUMB * ROCK), round(CRUMB * CO2, 1)) == (142, 2.8)
# metal: molar mass, mines in 2025 in t (data/T3/metals-in-a-year)
METALS = {"palladium": (106.42, 190), "platinum": (195.08, 170), "cobalt": (58.93, 310_000), "nickel": (58.69, 3_900_000), "copper": (63.55, 23_000_000), "iron": (55.85, 1_300_000_000)}
NEED = {k: grams(m, 150, 1000) * 100_000 / 1000 for k, (m, _) in METALS.items()}             # t for 100,000 t of product
assert [round(v) for v in NEED.values()] == [71, 130, 39, 39, 42, 37]


# ------------------------------------------------------------------------------------------------ the two heaps
def side(s):
    """kg of side product for 1 kg of product at the selectivity s."""
    return 1 / s - 1


assert [round(side(s), 3) for s in (0.90, 0.95, 0.98)] == [0.111, 0.053, 0.020]


def border(s, past=100, k=5):
    """The loading by mass, in percent, at which the catalyst weighs as much as the mistakes."""
    return 100 * side(s) * (1 + k) / past


assert (round(border(0.90), 3), round(border(0.98), 3)) == (0.667, 0.122)
# product, atom economy and waste in kg for 1 kg: with the used-up reagent, then with the catalyst
LEDGER = [("acetic acid", 5.929, 0.300), ("ethanol", 3.474, 0.0), ("vanillin", 1.229, 0.118), ("gluconic acid", 0.862, 0.0), ("cyclohexanol", 0.254, 0.0), ("xylitol", 0.167, 0.0),
          ("menthol", 0.163, 0.0), ("sorbitol", 0.140, 0.0)]
_M = {k: molar(k) for k in ("C2H4O2", "C2H6O", "C8H8O3", "C6H12O7", "C6H12O", "C5H12O5", "C10H20O", "C6H14O6")}
_LEFT = [(2 * 150.99 + 3 * 18.015, 18.015), (142.04 + 18.015, 0), (150.99 + 2 * 18.015, 18.015), (150.99 + 18.015, 0)] + 4 * [(101.83 / 4, 0)]
for (n_, a_, b_), m_, (p_, q_) in zip(LEDGER, _M.values(), _LEFT, strict=True):
    assert abs(a_ - p_ / m_) < 0.002 and abs(b_ - q_ / m_) < 0.002, (n_, p_ / m_, q_ / m_)


# ------------------------------------------------------------------------------------------------ small drawings
def road(c, stops, colour="ink", width=1.8, **kw):
    """A smooth line through its hills and valleys. The stops are the ends, the tops and the valleys, from left to right."""
    pts = []
    for (x0, y0), (x1, y1) in zip(stops, stops[1:]):
        for i in range(25):
            t = i / 24
            pts.append((x0 + t * (x1 - x0), y0 + (y1 - y0) * (1 - math.cos(math.pi * t)) / 2))
    c.path(pts, color=colour, width=width, **kw)


def metal(c, x, y, n=6, r=0.24, rows=2, colour=GREY):
    """A crumb of metal: rows of balls with the middle of the top row at (x, y)."""
    for j in range(rows):
        k = n + j
        for i in range(k):
            c.circle((x - (k - 1) * r + 2 * r * i, y - 1.72 * r * j), r, fill=tint(colour, 0.45), color=colour, width=0.7)


def molecule(c, x, y, pair=True, colour=MASS, w=1.0, h=0.5):
    """A molecule as a rounded body. With pair it carries two atoms of hydrogen on its lower side."""
    c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, h * 0.45, color=colour, width=1.0, fill=tint(colour, 0.7))
    if pair:
        for s in (-1, 1):
            hydrogen(c, x + 0.2 * s, y - h / 2 - 0.1)


def hydrogen(c, x, y, r=0.11):
    c.circle((x, y), r, fill="white", color="ink", width=0.8)


def oxygen(c, x, y, r=0.17):
    c.circle((x, y), r, fill=tint("#B91C1C", 0.55), color="#B91C1C", width=0.8)


def water(c, x, y):
    """A molecule of water: one ball of oxygen and two small ones."""
    hydrogen(c, x - 0.16, y - 0.13)
    hydrogen(c, x + 0.16, y - 0.13)
    oxygen(c, x, y)


def bin_(c, x, y, w=3.0, h=3.0, lean=0.25):
    """An open bin, wider at the top, with the middle of its floor at (x, y). Gives the width at a height."""
    c.path([(x - w / 2 - lean, y + h), (x - w / 2, y), (x + w / 2, y), (x + w / 2 + lean, y + h)], color="ink", width=1.6)
    return lambda v: w + 2 * lean * v / h


def ring(c, x, y, r, start, end, colour=ROUND, width=1.8, **kw):
    """A part of a circle from one angle to the other, in degrees, with a head at its end."""
    n = max(int(abs(end - start) / 4), 6)
    c.path([(x + r * math.cos(math.radians(start + (end - start) * i / n)), y + r * math.sin(math.radians(start + (end - start) * i / n))) for i in range(n + 1)], color=colour, width=width, **kw)


__all__ = ["BIRTH", "BY_SALT", "BY_WATER", "CO2", "CRUMB", "GONE", "GREY", "LEDGER", "MASS", "METALS", "NEED", "OXYGEN", "PAIR", "PD", "PEROXIDE", "Paper", "ROCK", "ROUND", "SLEDGE", "STRUT", "WATER", "bar",
           "beside", "bin_", "border", "dot", "glass", "grams", "half", "hydrogen", "liquid", "metal", "molecule", "oxygen", "ring", "road", "side", "tint", "water"]
