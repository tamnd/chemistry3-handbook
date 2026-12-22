"""Shared by the figures of P2, Chapter 2, on light: the phone as a meter. The glass is 6 cm wide, as in _p2_02.py, and the
stock is the first glass of the opening. Nothing here is measured."""

import math
import random

from _p2_02 import M_DYE

EPS = 1.30e5                                 # L/(mol cm) at 630 nm (vernier2025)
PATH = 6.0                                   # cm
STOCK = 1e-3 / M_DYE / 0.200                 # mol/L
A_STOCK = EPS * STOCK * PATH
STRAY = 0.01                                 # light that reaches the phone and did not go through the dye, a guess
assert round(STOCK * 1e6, 2) == 6.31 and round(A_STOCK, 2) == 4.92


def read(share):
    """The absorbance that the phone finds for this share of the stock, with stray light."""
    return -math.log10((10 ** (-A_STOCK * share) + STRAY) / (1 + STRAY))


def fit(xs, ys):
    n, mx, my = len(xs), sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    slope = sum((x - mx) * (y - my) for x, y in zip(xs, ys, strict=True)) / sxx
    cut = my - slope * mx
    s = math.sqrt(sum((y - cut - slope * x) ** 2 for x, y in zip(xs, ys, strict=True)) / (n - 2))
    return slope, cut, s, mx, sxx


# A simulated set: seven known glasses with 0 to 12 percent of the stock, and one unknown with 7 percent.
_rnd = random.Random(11)
SHARES = [0, 2, 4, 6, 8, 10, 12]
READ = [round(read(x / 100) + _rnd.gauss(0, 0.007), 3) for x in SHARES]
UNKNOWN = round(read(0.07) + _rnd.gauss(0, 0.007), 3)
SLOPE, CUT, SCATTER, MEAN_X, SXX = fit(SHARES, READ)
FOUND = (UNKNOWN - CUT) / SLOPE
ERROR = SCATTER / SLOPE * math.sqrt(1 + 1 / 7 + (FOUND - MEAN_X) ** 2 / SXX)


def light(v):
    """The part of the light from the number v of a pixel, 0 to 255 (sRGB, css2026)."""
    v /= 255
    return v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4


def pixel(part):
    return round(255 * (part * 12.92 if part <= 0.0031308 else 1.055 * part ** (1 / 2.4) - 0.055))


if __name__ == "__main__":
    print(READ, UNKNOWN, SLOPE, CUT, SCATTER, FOUND, ERROR, math.log10(1.01 / 0.01), light(128), pixel(0.5))
