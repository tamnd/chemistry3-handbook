"""The numbers of T3, Chapter 11, and its small drawings: a bag, a cup, a hand. Each number is computed here, and an `assert` compares
it with the words of the chapter. The bags are from a report of 2011 (single numbers, with the reference in the text), the pairs of
hands from two reports of 2011 and 2023, the prices from a report of 2022.
"""

import math
import random

from _t3 import GREY, MASS, words
from _t3_02 import graph, rect
from _t3_numbers import ITEMS, UK, WEIGHT
from chb.figlib import MAIN, tint

PAPER, BLUE = "#8F5B00", "#1F6FB8"


# ---------------------------------------------------------------------------------------------- the bags: g, items, kg CO2e for the month
BAG = {"thin plastic": (8.12, 5.88, 2.08), "paper": (55.20, 7.43, 5.523), "thick plastic": (34.94, 7.96, 6.924), "woven plastic": (115.83, 7.30, 21.510), "cotton": (183.11, 10.59, 271.533)}
COUNT = {k: ITEMS / n for k, (g, n, i) in BAG.items()}                                     # bags for one month
MONTH = {k: g * COUNT[k] for k, (g, n, i) in BAG.items()}                                  # grams for one month
PER_KG = {k: i / MONTH[k] * 1000 for k, (g, n, i) in BAG.items()}                          # kg CO2e for one kilogram of bag
assert [round(v, 1) for v in COUNT.values()] == [82.1, 65.0, 60.7, 66.2, 45.6]
assert [round(v / 1000, 2) for v in MONTH.values()] == [0.67, 3.59, 2.12, 7.66, 8.35]
assert [round(v, 1) for v in PER_KG.values()] == [3.1, 1.5, 3.3, 2.8, 32.5] and round(PER_KG["cotton"] / PER_KG["thin plastic"], 1) == 10.4
THIN, LINED = 2.08, 1.578                                                                  # the month without and with 40.3 % as bin liners
SAVED = (THIN - LINED) / 0.403                                                             # if every bag did it
ALL = THIN - SAVED
COTTON = BAG["cotton"][2]
assert round(SAVED, 2) == 1.25 and round(ALL, 2) == 0.83
FOUR = {"no second life": THIN, "40 of 100 line a bin": LINED, "all line a bin": ALL, "each used three times": THIN / 3}
TIES = {k: COTTON / v for k, v in FOUR.items()}
assert [math.ceil(v) for v in TIES.values()] == [131, 173, 326, 392]                       # the report prints 131, 173, 327 and 393
REPORT = (131, 173, 327, 393)
ONE_THIN, ONE_COTTON = THIN / COUNT["thin plastic"] * 1000, COTTON / COUNT["cotton"]       # g and kg for one bag
assert round(ONE_THIN, 1) == 25.3 and round(ONE_COTTON, 2) == 5.95 and math.ceil(ONE_COTTON * 1000 / ONE_THIN) == 236
assert round(183.11 / 8.12, 1) == 22.6 and [round(n / 52, 1) for n in REPORT] == [2.5, 3.3, 6.3, 7.6]

# ---------------------------------------------------------------------------------------------- the cup, our numbers, kg CO2e
CUP, PAPER_CUP = 0.30, 0.030


def tie(make, once, wash):
    """The number of uses at which the lasting thing and the thing for one use tie, or None."""
    return make / (once - wash) if once > wash else None


assert [round(tie(CUP, PAPER_CUP, w)) for w in (0.020, 0.028, 0.029)] == [30, 150, 300] and tie(CUP, PAPER_CUP, 0.03) is None
assert round(30.875 * 0.177, 1) == 5.5 and round(30.875 * 0.702, 1) == 21.7                # g for one wash of the report on cups

# ---------------------------------------------------------------------------------------------- salt and current
CL2, NAOH, H2 = 2 * WEIGHT["Cl"], WEIGHT["Na"] + WEIGHT["O"] + WEIGHT["H"], 2 * WEIGHT["H"]
OUT = {"chlorine": 1.0, "sodium hydroxide": 2 * NAOH / CL2, "hydrogen": H2 / CL2}          # kg
assert [round(v, 4) for v in OUT.values()] == [1.0, 1.1283, 0.0284]
MOLES = {"chlorine": 1, "sodium hydroxide": 2, "hydrogen": 1}
PRICE = {"chlorine": 165, "sodium hydroxide": 224, "hydrogen": 1642}                       # euro for a tonne, mean of 2010 to 2020
CURRENT = 2.5                                                                              # kWh for 1 kg of chlorine, our round number


def shares(weight):
    s = sum(weight.values())
    return {k: v / s for k, v in weight.items()}


BY = {"mass": shares(OUT), "money": shares({k: OUT[k] * PRICE[k] for k in OUT}), "moles": shares(MOLES)}
assert [round(CURRENT * BY[k]["chlorine"], 2) for k in BY] == [1.16, 0.89, 0.62]
assert [[round(100 * v) for v in BY[k].values()] for k in BY] == [[46, 52, 1], [36, 54, 10], [25, 50, 25]]
PER_KG_KWH = {k: {p: CURRENT * BY[k][p] / OUT[p] for p in OUT} for k in BY}                # kWh for 1 kg of each product
assert [[round(v, 2) for v in PER_KG_KWH[k].values()] for k in BY] == [[1.16, 1.16, 1.16], [0.89, 1.21, 8.84], [0.62, 1.11, 21.98]]


def money_share(times):
    """The share of each product by money when the price of chlorine is `times` the mean."""
    return shares({k: OUT[k] * PRICE[k] * (times if k == "chlorine" else 1) for k in OUT})


assert [round(100 * money_share(t)["chlorine"]) for t in (0.5, 1, 2)] == [22, 36, 52]


# ---------------------------------------------------------------------------------------------- how often does the larger one win?
def phi(z):
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def right(ratio, sa=0.30, sb=0.30, shared=0.0):
    """How often the one with the larger middle is really larger. sa, sb are the spreads of ln x, shared the part of the variance in common."""
    return phi(math.log(ratio) / math.sqrt(sa ** 2 + sb ** 2 - 2 * shared * sa * sb))


assert [round(100 * right(r)) for r in (1.1, 1.5, 2)] == [59, 83, 95] and round(100 * right(1.1, shared=0.8)) == 69


def pairs(n, ratio, spread=0.30, shared=0.0, seed=11):
    """n draws of (A, B). A has the middle 1 and B the middle `ratio`; a part `shared` of the variance is the same draw for both."""
    r, out = random.Random(seed), []
    own, both = spread * math.sqrt(1 - shared), spread * math.sqrt(shared)
    for _ in range(n):
        z = r.gauss(0, both)
        out.append((math.exp(z + r.gauss(0, own)), ratio * math.exp(z + r.gauss(0, own))))
    return out


for _r, _s in ((1.1, 0), (1.5, 0), (2, 0), (1.1, 0.8)):
    _p = pairs(200_000, _r, shared=_s, seed=3)
    assert abs(sum(b > a for a, b in _p) / len(_p) - right(_r, shared=_s)) < 0.004

# ---------------------------------------------------------------------------------------------- pairs of dry hands, g CO2e (report of 2011)
HANDS = {"hands in": 4.59, "hands under": 8.14, "cloth roll": 10.9, "paper": 15.5, "warm air": 17.8}
_sa, _sb = math.sqrt(math.log(1 + 0.52 ** 2)), math.sqrt(math.log(1 + 0.54 ** 2))
assert round(5.71 / 3.23, 2) == 1.77 and round(100 * (1 - right(5.71 / 3.23, _sa, _sb))) == 21      # nothing in common, our sum


def drying(power, seconds, tail=0.0, tail_power=0.0, wait=0.0, wait_power=0.0):
    """Wh for one pair of hands."""
    return (power * seconds + tail * tail_power + wait * wait_power) / 3600


OLD_HANDS, NEW_HANDS = drying(1500, 20, 1.5, 750, 429, 1), drying(1450, 8, 0.7, 725, 11758 * 3600 / 260000, 0.44)
assert (round(OLD_HANDS, 1), round(NEW_HANDS, 1)) == (8.8, 3.4) and round(533 / 260, 2) == 2.05 and round(8.14 / 2.05, 1) == 4.0
assert round(OLD_HANDS / NEW_HANDS, 1) == 2.6 and round(8.14 / 2.05 / (OLD_HANDS / NEW_HANDS), 1) == 1.5
assert (round(5070 / 260, 1), round(4462 / 260, 1)) == (19.5, 17.2)
WARM = drying(2300, 31, 1.5, 1150, 418, 0.4)
assert round(WARM, 1) == 20.3 and round(100 / 350, 2) == 0.29
NAPPIES = {"thrown away": 550, "cloth, on the average": 570, "cloth, washed with care": 570 * 0.60, "cloth, 90 °C and dryer": 570 * 1.75}
assert [round(v) for v in NAPPIES.values()] == [550, 570, 342, 998]


# ---------------------------------------------------------------------------------------------- small drawings
def bag(c, x, y, s=1.0, colour=MASS, k=0.75, width=1.2, handles=True):
    """A shopping bag with two handles, its middle at (x, y), about 1.5 s wide and 2.2 s high."""
    c.polygon([(x - 0.62 * s, y + 0.45 * s), (x + 0.62 * s, y + 0.45 * s), (x + 0.75 * s, y - 1.0 * s), (x - 0.75 * s, y - 1.0 * s)], fill=tint(colour, k), color=colour, width=width)
    if handles:
        for dx, dy in ((0.0, 0.0), (0.1, 0.1)):
            c.path([(x + (dx - 0.33 * math.cos(t)) * s, y + (0.45 + dy * 0 + (0.72 - dy) * math.sin(t)) * s) for t in [math.pi * i / 16 for i in range(17)]], color=colour, width=width)


def mug(c, x, y, s=1.0, colour=MASS, handle=True):
    """A cup with a handle, or a paper cup without one. About 1.2 s wide and 1.2 s high."""
    low = 0.42 if handle else 0.33
    c.polygon([(x - 0.5 * s, y + 0.55 * s), (x + 0.5 * s, y + 0.55 * s), (x + low * s, y - 0.55 * s), (x - low * s, y - 0.55 * s)], fill=tint(colour, 0.75), color=colour, width=1.1)
    if handle:
        c.path([(x + (0.46 + 0.32 * math.sin(t)) * s, y + (0.05 + 0.3 * math.cos(t)) * s) for t in [math.pi * i / 14 for i in range(15)]], color=colour, width=1.8)


def bar(c, x, y, w, h, colour=MASS, hatch=False, k=0.55):
    """A lying bar from (x, y) with the length w. hatch marks a bar that must also read without colour."""
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill=tint(colour, k), color=colour, width=0.8)
    if hatch:
        step, n = 0.22, int((w + h) / 0.22)
        for i in range(1, n + 1):
            a, b = x + i * step, y
            p = (a, b) if a <= x + w else (x + w, y + a - x - w)
            q = (a - h, y + h) if a - h >= x else (x, y + a - x)
            if 0 <= q[1] - y <= h + 1e-9 and 0 <= p[1] - y <= h + 1e-9:
                c.segment(p, q, color=colour, width=0.5, layer=MAIN)


def table(c, x, y, widths, rows, step=0.62, head=True, colours=None):
    """Rows of words from the upper left corner (x, y), left-aligned, with a rule under the head."""
    for r, row in enumerate(rows):
        xx = x
        for i, (w, t) in enumerate(zip(widths, row)):
            words(c, xx, y - r * step, t, pos="right", colour=(GREY if head and r == 0 else (colours or {}).get((r, i), "ink")))
            xx += w
    if head:
        c.segment((x, y - 0.33), (x + sum(widths), y - 0.33), color=GREY, width=0.8)


__all__ = ["ALL", "BAG", "BLUE", "BY", "COTTON", "COUNT", "CL2", "CUP", "CURRENT", "FOUR", "GREY", "H2", "HANDS", "LINED", "MASS", "MONTH", "NAOH", "NAPPIES", "ONE_COTTON", "ONE_THIN", "OUT", "PAPER",
           "PAPER_CUP", "PER_KG", "PER_KG_KWH", "PRICE", "REPORT", "SAVED", "THIN", "TIES", "UK", "WARM", "bag", "bar", "graph", "money_share", "mug", "pairs", "phi", "rect", "right", "shares",
           "table", "tie", "words"]
