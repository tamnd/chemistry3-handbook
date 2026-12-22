"""Shared by the figures of P2, Chapter 7: the colours of the chapter, its glass with foam, and the numbers of the text.

The same substance or path has the same colour in each figure. Each number that the text of the chapter gives and that
more than one figure uses is checked here with an `assert`.
"""

import math
import random

from chb.figlib import BACK, tint

# The colours of the chapter. Lines with these colours have a contrast of 3:1 or more on white.
PEROXIDE = "#4C7391"     # hydrogen peroxide, and the path without a catalyst, grey-blue
O2 = "#6D1A4D"           # oxygen, dark red
IODIDE = "#9A6FC4"       # iodide, violet (as in Chapter 6)
YEAST = "#A8651E"        # yeast and enzymes, brown
MARK = "#0F6868"         # the path with a catalyst, a fit, a limit
RED = "#B3471B"          # a second temperature, or something that does not work

# The peroxide molecule for the boxes of particles: two oxygen atoms and a hydrogen atom at each end.
SHAPES = {"H2O2": [("O", -0.52, 0), ("O", 0.52, 0), ("H", -0.82, 0.62), ("H", 0.82, -0.62)]}

R = 8.31446261815324e-3  # kJ/(mol K)
ZERO_C = 273.15
ROOM = ZERO_C + 25       # K

# The falling apart of hydrogen peroxide, for 1 mol of it: activation energies in kJ/mol, one for each path.
WATER_EA = 210           # the O-O bond breaks in pure water (petersson2026)
STEEL_EA = 14.8 * 4.184  # on the wall of a steel tube, from 14,800 cal/mol (lin1991)
IODIDE_EA = 56           # with iodide (dolhun2012, second-hand)
CATALASE_EA = 12.9       # in the catalase of a mould (milek2018)
HEAT = -285.83 + 191.17  # kJ/mol, the enthalpy change, H2O2(aq) -> H2O(l) + 1/2 O2(g) (wagman1968)
assert round(STEEL_EA, 1) == 61.9 and round(HEAT, 2) == -94.66

# Hydrogen iodide, H2 + I2 <-> 2 HI, all gases (hinshelwood1929, pages 47, 57 and 243 to 245, from Bodenstein 1899).
CAL = 4.184e-3                                         # kJ in one thermochemical calorie
HI_BACK, HI_FORTH, HI_GOLD = 44000 * CAL, 40000 * CAL, 25000 * CAL    # kJ/mol: 2 HI falls apart, forms, falls apart on gold
assert [round(e) for e in (HI_BACK, HI_FORTH, HI_GOLD)] == [184, 167, 105]
# At 700 K he gives 0.172 and 0.00310 for time in minutes and concentrations in mol per 22.4 L, and he counts the HI.
# Two HI are one turn of the reaction, so each constant is halved. L/(mol s).
KF, KB = (0.172 * 22.4 / 60 / 2, 0.00310 * 22.4 / 60 / 2)
K_HI = KF / KB
assert round(KF, 4) == 0.0321 and round(KB, 6) == 0.000579 and round(K_HI, 1) == 55.5


def fraction(ea, kelvin=ROOM):
    """The part exp(-Ea/RT) of the meetings that have the activation energy ea (kJ/mol)."""
    return math.exp(-ea / (R * kelvin))


def blob(x, y, w, h, seed=1, n=72):
    """The outline of an enzyme as a lumpy closed curve around (x, y), w wide and h high. It is a sign, not a shape."""
    rnd = random.Random(seed)
    waves = [(k, 0.10 / k ** 0.5 * rnd.uniform(0.6, 1.0), rnd.uniform(0, 2 * math.pi)) for k in (2, 3, 5)]
    out = []
    for i in range(n):
        a = 2 * math.pi * i / n
        q = 1 + sum(s * math.cos(k * a + p) for k, s, p in waves)
        out.append((x + w / 2 * q * math.cos(a), y + h / 2 * q * math.sin(a)))
    return out


def glass(c, x, y, w, h, level, foam=0.0, over=False, bubbles=0, seed=1, yeast=False):
    """An open glass with its lower left corner at (x, y): liquid up to `level`, foam of the height `foam` on it, all in
    parts of h. With `over` the foam runs down the outer side."""
    rnd = random.Random(seed)
    top = y + level * h
    c.path([(x, y), (x + w, y), (x + w, top), (x, top)], color=None, closed=True, layer=BACK, fill=tint(PEROXIDE, 0.88))
    c.segment((x, top), (x + w, top), color="muted", width=0.5)
    if yeast:
        c.path([(x, y), (x + w, y), (x + w, y + 0.05 * h), (x, y + 0.05 * h)], color=None, closed=True, fill=YEAST)
    for _ in range(bubbles):
        c.circle((x + w * rnd.uniform(0.08, 0.92), y + h * rnd.uniform(0.08, max(level - 0.05, 0.1))), 0.05 * w,
                 color="muted", width=0.4, fill="white")
    r = 0.075 * w
    rows = int(foam * h / (1.6 * r))
    for j in range(rows):
        wide = x + w * (1.10 if over and top + j * 1.6 * r > y + h else 1.0)
        left = x - w * (0.10 if over and top + j * 1.6 * r > y + h else 0.0)
        n = int((wide - left) / (1.75 * r)) - j % 2
        for i in range(n):
            q = r * rnd.uniform(0.7, 1.1)
            edge = r + 0.9 * r * (j % 2)
            c.circle((left + edge + (wide - left - 2 * edge) * i / max(n - 1, 1), top + r + (j + rnd.uniform(-0.12, 0.12))
                      * 1.6 * r), q, color="muted", width=0.4, fill="white")
    if over:
        for i in range(9):
            for side in (x - r, x + w + r):
                c.circle((side + rnd.uniform(-0.4, 0.4) * r, y + h * (1.0 - 0.09 * i)), r * rnd.uniform(0.7, 1.0),
                         color="muted", width=0.4, fill="white")
    c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], width=1.1)

# Invertase, Michaelis and Menten 1913 (johnson2011): mmol/L of sucrose, fructose and glucose, and mmol/(L min).
KM, K_FRU, K_GLU, RMAX = 16.7, 58.8, 91.0, 0.76
SUGARS = ("20.8", "41.6", "83", "166.7", "333")         # mmol/L at the start of the five runs


def busy(s):
    """The part of the enzymes that hold a sugar molecule, at s mmol/L of sugar and no product."""
    return s / (KM + s)


assert [round(RMAX * busy(s), 2) for s in (20.8, 83, 333)] == [0.42, 0.63, 0.72]


def runs(table):
    """The five runs of 1913 as {sugar: ([min], [mmol/L of sugar split])}, up to 210 min, from a table of read_table()."""
    out = {}
    for name in SUGARS:
        s = float(name)
        rows = [(t, s * p) for c, t, p in zip(table["sucrose_mmol_per_L"], table["t_min"], table["part_reacted"], strict=True)
                if c == s and t <= 210]
        out[name] = ([t for t, _ in rows], [p for _, p in rows])
    return out


def start_rate(ts, ps, whole):
    """The slope at the start and its standard error, from a t + b t^2 through the points up to 80 percent of `whole`."""
    pairs = [(t, p) for t, p in zip(ts, ps, strict=True) if p < 0.8 * whole]
    t2, t3, t4 = (sum(t ** n for t, _ in pairs) for n in (2, 3, 4))
    y1, y2 = (sum(p * t ** n for t, p in pairs) for n in (1, 2))
    det = t2 * t4 - t3 ** 2
    a, b = (y1 * t4 - y2 * t3) / det, (t2 * y2 - t3 * y1) / det
    left = sum((p - a * t - b * t * t) ** 2 for t, p in pairs) / (len(pairs) - 2)
    return a, math.sqrt(left * t4 / det)


# A metal with places for two kinds of guests: b and o say how strongly carbon monoxide and oxygen hold on, times how much
# of each is there. The share of the places that hold each, and the rate, which goes as the product of the two shares.
def shares(b, o):
    """(places with carbon monoxide, places with oxygen, empty places), as parts of all."""
    whole = 1 + b + o
    return b / whole, o / whole, 1 / whole


def meet(b, o):
    s = shares(b, o)
    return s[0] * s[1]


assert max((meet(b / 100, 1), b) for b in range(1, 2001))[1] == 200     # with o = 1 the best is b = 1 + o = 2


def smooth(stations, n=30):
    """A curve through (x, energy) stations with a level tangent at each of them: the shape of a drawn profile."""
    out = [stations[0]]
    for (x0, e0), (x1, e1) in zip(stations, stations[1:], strict=False):
        out += [(x0 + (x1 - x0) * i / n, e0 + (e1 - e0) * (1 - math.cos(math.pi * i / n)) / 2) for i in range(1, n + 1)]
    return out


# Dinitrogen monoxide, N2O -> N2 + 1/2 O2 (hinshelwood1929, page 244, and wagman1968), kJ/mol: for two problems.
N2O_GAS, N2O_GOLD, N2O_END = round(58500 * CAL), round(29000 * CAL), -82
assert (N2O_GAS, N2O_GOLD) == (245, 121)
