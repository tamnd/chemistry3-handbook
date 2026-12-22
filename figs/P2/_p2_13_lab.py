"""Shared by the two figures of the home lab of P2, Chapter 13: the cups, their computed pH, and simulated readings.

No person has made the cups yet. The sparkling water is taken to hold 0.050 mol/L of dissolved gas and the tap water with
its juice to have room for 0.20 mmol of protons in a cup. Both are our own guesses. The scatter is random numbers with a
fixed seed. The constants of carbonic acid are those of pure water at 25 °C, as in Chapter 8.
"""

import random

from _p2_13 import line

K1, K2, KW = 10 ** -6.35, 10 ** -10.33, 1.0e-14
STOCK = 5.0 / 84.006 / 100 * 1000                      # mmol in one mL: 5 g of baking soda in 100 mL
FIZZ = 0.050                                           # mmol of carbon dioxide in one g of sparkling water
TAP = 0.20                                             # mmol of hydrogencarbonate in the tap water and the juice of one cup


def cup(ml, fizz):
    """The pH of a cup of 100 g with these mL of the stock and these g of sparkling water, if no gas leaves."""
    volume = (100 + fizz) / 1000
    base = (STOCK * ml + TAP) / 1000 / volume
    carbon = base + FIZZ * fizz / 1000 / volume
    lo, hi = 2.0, 12.0
    for _ in range(60):
        mid = (lo + hi) / 2
        h = 10 ** -mid
        have = carbon * (K1 * h + 2 * K1 * K2) / (h * h + K1 * h + K1 * K2) + KW / h - h
        lo, hi = (mid, hi) if have < base else (lo, mid)
    return lo


REFERENCE = cup(4, 15)
DOSES = (0, 1, 2, 4, 6)


def needed(ml):
    """The g of sparkling water that bring the cup to the colour of the reference."""
    lo, hi = 0.0, 80.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if cup(ml, mid) > REFERENCE else (lo, mid)
    return lo


EXACT = [needed(n) for n in DOSES]
_chance = random.Random(13)
READINGS = [[round(g * (1 + _chance.gauss(0, 0.10)) + _chance.gauss(0, 0.4), 1) for g in EXACT] for _ in range(2)]
SALT = [round(EXACT[0] * (1 + _chance.gauss(0, 0.10)) + _chance.gauss(0, 0.4), 1) for _ in range(2)]
MEANS = [(a + b) / 2 for a, b in zip(*READINGS)]
SLOPE, HEIGHT, ERROR, REST = line(DOSES, MEANS)
