r"""Shared by the figures of T4, Chapter 5: the numbers of the chapter with their checks, the way of a hundred atoms, a field, and dots.

    kept(3)                           # the share of the nitrogen that is still not acid after three rounds
    harvest(100, 25)                  # kg of nitrogen in the harvest of our model field with 100 kg from the bag
    crowd(c, 2, 1, 100, {0: RIGHT})   # a square of a hundred dots

Gases are ideal. The curve of the field is a model with our round numbers, and each page with it says so.
"""

import csv
import math
import os

from _t4 import BACK, ENERGY, FILL, GONE, GREY, LINE, MAIN, MARK, MASS, RIGHT, ROUND, STRUT, WRONG, arrow, cross, diamond, dot, dotted_box, hook, page, says, stream, tint, tonne, unit, words
from _t4_06 import curve, mark, plot, rect
from _t4_07 import band, bars, chem, house, panel, tree, water, works
from _t4_08 import bag, ground, wheat
from _t4_numbers import constant, molar, root, standard

from chb.figlib import FULL, figure
from chb.figlib import particles as pt

NITROGEN, PHOSPHORUS, POTASSIUM, BROWN, PLATINUM, LEAF, SOIL, SKY = "#1D4ED8", "#B45309", "#7C3AED", "#A0522D", "#8A93A0", "#15803D", "#7C5A2E", "#2563A8"
PER_YEAR = 273                                                       # kg of carbon dioxide that warm as much as 1 kg of nitrous oxide [@epagwp2026]


def data(*path):
    """The rows of a CSV file below data/, without its comment lines."""
    base = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data")
    with open(os.path.join(base, *path), encoding="utf-8") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


# ------------------------------------------------------------------------------------------ the net
BURN = {"NO": -905.5, "N2O": -1102.4, "N2": -1266.5}                 # kJ for 4 mol of ammonia, water as a gas; the enthalpy of N2O is 82.05 kJ/mol
CP = 33.0                                                            # J/(mol K), one mole of the gas behind the net


def warms(share):
    """How many kelvin a gas with this share of ammonia gets warmer at the net, if all of it becomes NO and no heat leaves."""
    return -BURN["NO"] / 4 * 1000 * share / (CP * (1 + share / 4))


assert round(warms(0.10)) == 669 and round(warms(0.09)) == 604


# ------------------------------------------------------------------------------------------ brown gas
NO_IN, O2_IN = 0.0976, 0.0624                                        # the shares behind the net for 10 % of ammonia in dry air


def brown(celsius, bar=1.0, no=NO_IN, o2=O2_IN):
    """The share of the NO that is NO2 at equilibrium, without heat capacities, as in the table of the chapter."""
    k = constant("brown gas", celsius, False)
    return root(lambda x: x * x / ((1 - x) ** 2 * (o2 - no * x / 2) / (1 - no * x / 2) * bar) - k, 1e-9, min(1, 2 * o2 / no) - 1e-9)


assert [round(100 * brown(t), 1) for t in (100, 200, 300, 400, 506, 700, 900)] == [99.9, 97.4, 78.9, 44.8, 18.8, 4.1, 1.3]
assert [round(100 * brown(t, 8), 1) for t in (200, 300, 400, 506)] == [99.0, 90.3, 66.5, 37.4]


def half_time(celsius, bar=1.0, no=0.10, o2=0.06):
    """Seconds until half of the NO is NO2, for oxygen that stays: 1/(2 k [NO] [O2]) with k = 3.3e-39 exp(530 K/T) cm6/s [@atkinson2004]."""
    t = celsius + 273.15
    n = bar * 1e5 / (1.380649e-23 * t) * 1e-6
    return 1 / (2 * 3.3e-39 * math.exp(530 / t) * no * n * o2 * n)


assert [round(half_time(t), 1) for t in (40, 300)] == [8.7, 62.7] and round(half_time(40, 8), 2) == 0.14, [half_time(t) for t in (40, 300)] + [half_time(40, 8)]


def kept(rounds):
    """The share of the nitrogen that is still NO after some rounds: a third of it each time."""
    return 3.0 ** -rounds


assert [round(100 * kept(n), 2) for n in (1, 2, 3, 4)] == [33.33, 11.11, 3.70, 1.23]

# ------------------------------------------------------------------------------------------ the bag
N, P, K = molar("N"), molar("P"), molar("K")
P_IN_OXIDE, K_IN_OXIDE = 2 * P / molar("P2O5"), 2 * K / molar("K2O")
SHARE_N = {"urea": 2 * N / molar("CH4N2O"), "ammonium nitrate": 2 * N / molar("N2H4O3"), "ammonium sulfate": 2 * N / molar("N2H8SO4"), "ammonium phosphate": 2 * N / molar("N2H9PO4")}
assert [round(100 * x, 1) for x in SHARE_N.values()] == [46.6, 35.0, 21.2, 21.2]
assert [round(x, 1) for x in (50 * 0.15, 50 * 0.15 * P_IN_OXIDE, 50 * 0.15 * K_IN_OXIDE)] == [7.5, 3.3, 6.2] and round(7.5 * (1 + P_IN_OXIDE + K_IN_OXIDE), 1) == 17.0
assert round(100 / SHARE_N["urea"], 0) == 214

# ------------------------------------------------------------------------------------------ the way to the plate, of 100 atoms of a bag
IN_HARVEST, TO_TABLE = 45, 0.75                                      # [@wangnitrogen2026], and our round number for mill, shop and kitchen
KEPT = {"eggs": 0.25, "milk": 0.24, "poultry": 0.196, "pork": 0.085, "lamb": 0.063, "beef": 0.038}   # [@owidfeedprotein2026]
ARRIVE = {"bread": IN_HARVEST * TO_TABLE, **{k: IN_HARVEST * TO_TABLE * v for k, v in KEPT.items()}}
assert {k: round(v, 1) for k, v in ARRIVE.items()} == {"bread": 33.8, "eggs": 8.4, "milk": 8.1, "poultry": 6.6, "pork": 2.9, "lamb": 2.1, "beef": 1.3}

# ------------------------------------------------------------------------------------------ the field, a model with our round numbers
TOP, BEND = 90, 130                                                  # kg of nitrogen on a hectare


def harvest(given, soil=25):
    """kg of nitrogen in the harvest of a hectare, against the kg that the bag gave. The soil alone gives `soil`."""
    return soil + TOP * (1 - math.exp(-given / BEND))


def best(ratio):
    """The amount at which one more kg of nitrogen brings `ratio` kg in the harvest."""
    return BEND * math.log(TOP / (BEND * ratio))


assert [round(harvest(x)) for x in (0, 50, 100, 150, 200, 300)] == [25, 54, 73, 87, 96, 106]
assert [round(harvest(x + 50) - harvest(x)) for x in (0, 50, 100, 150)] == [29, 20, 13, 9] and [round(best(r)) for r in (0.25, 0.4)] == [132, 71]


# ------------------------------------------------------------------------------------------ drawing
def crowd(c, x0, y0, number, inks, step=0.3, r=0.1, across=10):
    """`number` dots in rows from the lower left. inks is a list of (how many, colour): the first dots at the top left get the first colour."""
    rows, k = math.ceil(number / across), 0
    for many, ink in inks:
        for _ in range(many):
            i, j = k % across, rows - 1 - k // across
            c.circle((x0 + step * i, y0 + step * j), r, color=ink, width=0.7, fill=tint(ink, 0.35) if ink != "light" else "#ffffff")
            k += 1
    assert k == number, (k, number)


def plate(c, x, y, w=1.7, ink=GREY):
    """A plate with a slice of bread, from the side."""
    c.path([(x - w / 2, y + 0.18), (x - 0.3 * w, y), (x + 0.3 * w, y), (x + w / 2, y + 0.18)], closed=True, color=ink, width=1.1, fill=tint(ink, 0.85))
    c.path([(x - 0.24 * w, y + 0.2), (x - 0.26 * w, y + 0.45), (x - 0.12 * w, y + 0.62), (x + 0.12 * w, y + 0.62), (x + 0.26 * w, y + 0.45), (x + 0.24 * w, y + 0.2)], closed=True, color=PHOSPHORUS, width=1.0, fill=tint(PHOSPHORUS, 0.6))


def cow(c, x, y, s=1.0, ink=GREY):
    """A cow as a few simple shapes, with its feet on y."""
    for a in (-0.55, -0.35, 0.3, 0.5):
        c.segment((x + s * a, y), (x + s * a, y + 0.45 * s), color=ink, width=1.8)
    c.rounded_rect(x - 0.7 * s, y + 0.4 * s, x + 0.6 * s, y + 0.98 * s, 0.16 * s, color=ink, width=1.0, fill=tint(ink, 0.7))
    c.rounded_rect(x + 0.55 * s, y + 0.72 * s, x + 0.98 * s, y + 1.08 * s, 0.1 * s, color=ink, width=1.0, fill=tint(ink, 0.7))
    c.segment((x + 0.62 * s, y + 1.08 * s), (x + 0.57 * s, y + 1.22 * s), color=ink, width=1.2)
    c.segment((x - 0.7 * s, y + 0.9 * s), (x - 0.8 * s, y + 0.5 * s), color=ink, width=1.2)


def plants(c, x0, x1, y, high=1.0, step=0.28):
    """A row of wheat."""
    x = x0
    while x <= x1 + 1e-6:
        wheat(c, x, y, high * (0.93 + 0.07 * math.sin(9 * x)))
        x += step


__all__ = [n for n in dir() if not n.startswith("__")]
