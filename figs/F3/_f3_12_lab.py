"""The bags of coins and the numbers of the end pages of F3, Chapter 12. The coins are made up: a light kind of 2.30 g and a heavy kind of
3.92 g, on a scale with a step of 1 g. Each number that the text gives is checked here with an `assert`."""

import math

from _f3_12 import HEAVY, INTERVAL, LIGHT, tint

COIN_LIGHT, COIN_HEAVY = 2.30, 3.92
M_LIGHT, M_HEAVY = round(10 * COIN_LIGHT) / 10, round(10 * COIN_HEAVY) / 10      # from ten coins on the scale
U_ROUND = 1 / math.sqrt(12)                                                    # the rounding to 1 g
BAGS = {"A": 4, "B": 7, "C": 1}                                                # heavy coins among 10
DISPLAY = {b: round((10 - n) * COIN_LIGHT + n * COIN_HEAVY) for b, n in BAGS.items()}
assert (M_LIGHT, M_HEAVY) == (2.3, 3.9) and DISPLAY == {"A": 29, "B": 34, "C": 25}


def found(display):
    """The heavy coins in a bag of 10 from its display, and the uncertainty of this number."""
    m = display / 10
    x = (m - M_LIGHT) / (M_HEAVY - M_LIGHT)
    u = math.sqrt((U_ROUND / 10) ** 2 + ((1 - x) * U_ROUND / 10) ** 2 + (x * U_ROUND / 10) ** 2)
    return 10 * x, 10 * u / (M_HEAVY - M_LIGHT)


assert [f"{found(DISPLAY[b])[0]:.1f}" for b in "ABC"] == ["3.8", "6.9", "1.3"]
assert [f"{found(DISPLAY[b])[1]:.1f}" for b in "ABC"] == ["0.2", "0.2", "0.2"]


def coin(c, x, y, heavy, r=None):
    colour = HEAVY if heavy else LIGHT
    c.circle((x, y), r or (0.36 if heavy else 0.27), fill=tint(colour, 0.45), color=colour, width=0.9)


# A sugar molecule C12H22O11 of which every atom is the common isotope. Shares from refs/nistisotopes2015.yaml.
ALL_COMMON = 0.9893 ** 12 * 0.999885 ** 22 * 0.99757 ** 11
assert f"{0.9893 ** 12:.2f}" == "0.88" and f"{100 * (1 - ALL_COMMON):.0f}" == "15"

__all__ = ["ALL_COMMON", "BAGS", "COIN_HEAVY", "COIN_LIGHT", "DISPLAY", "INTERVAL", "M_HEAVY", "M_LIGHT", "U_ROUND", "coin", "found"]
