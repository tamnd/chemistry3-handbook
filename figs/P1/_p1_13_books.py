"""Shared by the figures of the home lab of Chapter 13: the syringe on end, and the simulated readings with their analysis.

Nobody has done the lab. The readings follow the law of Boyle, a plunger that rubs with a fixed force, and a random scatter.
"""

import numpy as np
from _p1_13 import AIR, AREA, MERCURY, PUSH

from chb.figlib import BACK, tint
from chb.figlib import physics as ph

G = 9.80665                                             # m/s2
P0 = 101.3                                              # kPa, one atmosphere
RUB, SCATTER, SEED = 2.0, 0.07, 13                      # N, mL, and the number of the chapter
KPA = G / AREA / 1e3                                    # kPa for one kilogram
LOADS = np.array([0, 0.5, 1, 1.5, 2])                   # kg


def room(kg, rub=0.0):
    """The volume in mL that the law gives for 10 mL at first; rub in N, minus on the way in."""
    return 10 * P0 / (P0 + kg * KPA + rub / AREA / 1e3)


def readings(seed=SEED):
    """(way in for all loads, way out for 1.5, 1, 0.5 and 0 kg), in mL to one decimal."""
    rng = np.random.default_rng(seed)
    way_in = [round(room(m, -RUB) + rng.normal(0, SCATTER), 1) for m in LOADS]
    way_in[0] = 10.0                                    # set by hand before the tip goes into the clay
    way_out = [round(room(m, RUB) + rng.normal(0, SCATTER), 1) for m in LOADS[3::-1]]
    return way_in, way_out


IN, OUT = readings()
X = LOADS[:4] * KPA                                     # kPa that the books add
MEANS = np.array([10.0] + [(IN[i] + OUT[3 - i]) / 2 for i in (1, 2, 3)])
LINE = ph.linear_fit(X, 1 / MEANS)
FOUND = LINE.intercept / LINE.slope                     # kPa, the pressure of the air by the books
assert round(KPA, 1) == 59.4 and [round(room(m), 2) for m in LOADS] == [10, 7.73, 6.3, 5.32, 4.6]


def stand(c, x, y, ml, plate=True):
    """A 10 mL syringe on its tip, drawn in cm. (x, y) is the inner bottom of the barrel. Gives the y of the thumb plate."""
    r, k = 0.725, 0.6056                                # cm, cm for 1 mL
    top, face = y + 11.6 * k, y + ml * k
    c.polygon([(x - r, y), (x + r, y), (x + r, face), (x - r, face)], color=None, fill=tint(AIR, 0.75), layer=BACK)
    c.path([(x - r - 0.5, top), (x - r, top), (x - r, y), (x - 0.2, y), (x - 0.2, y - 1.0)], width=1.0)
    c.path([(x + r + 0.5, top), (x + r, top), (x + r, y), (x + 0.2, y), (x + 0.2, y - 1.0)], width=1.0)
    c.polygon([(x - r, face), (x + r, face), (x + r, face + 0.4), (x - r, face + 0.4)], fill=tint("ink", 0.35), width=0.7)
    end = face + 7.6
    c.polygon([(x - 0.18, face + 0.4), (x + 0.18, face + 0.4), (x + 0.18, end), (x - 0.18, end)], fill=tint("ink", 0.85), width=0.7)
    if plate:
        c.polygon([(x - 0.95, end), (x + 0.95, end), (x + 0.95, end + 0.2), (x - 0.95, end + 0.2)], fill=tint("ink", 0.6), width=0.7)
    for m in range(11):
        c.segment((x + r, y + m * k), (x + r - (0.5 if m % 5 == 0 else 0.28), y + m * k), width=0.5)
    return end + 0.2


def clay(c, x, y, w=5.0, h=2.0):
    """A lump of clay on the board, with the tip of the syringe in it. y is the top of the board."""
    c.path([(x - w / 2, y), (x - 0.42 * w, y + 0.6 * h), (x - 0.24 * w, y + h), (x + 0.24 * w, y + h), (x + 0.42 * w, y + 0.6 * h),
            (x + w / 2, y)], closed=True, width=0.9, fill=tint(PUSH, 0.72), layer=BACK)


def book(c, x, y, w, h, words, colour=MERCURY):
    c.rounded_rect(x - w / 2, y, x + w / 2, y + h, 0.25, width=0.9, fill=tint(colour, 0.8))
    if words:
        c.text((x, y + h / 2), words, pos="center", size="footnotesize")
