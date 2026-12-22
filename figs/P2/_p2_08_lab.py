"""Shared by the two figures of the home lab of P2, Chapter 8: the twelve cups, their computed pH, and simulated readings.

No person has made the cups yet. The hue against the pH follows the shades of our own drawing (CABBAGE in _p2_08), so
real juice can differ. The scatter is random numbers with a fixed seed.
"""

import colorsys
import random

from _p2_08 import CABBAGE, KA, KW, root

CITRIC = (10 ** -2.96, 10 ** -4.38, 10 ** -5.68)       # iupac2026, at 20 °C in 0.1 mol/L of salt
CARBONIC = (10 ** -6.37, 10 ** -10.33)                 # from wagman1968, as in Section 6
C = 2.5 / 192.12 / 0.050                               # the stocks in mol/L: 2.5 g of each powder in 50 mL of water
B = 2.5 / 84.01 / 0.050
DRY, WET = 2.5 / 105.99 / 0.050, 2.5 / 286.14 / 0.050  # washing soda without water, and with ten water molecules


def cup_ph(citric=0.0, vinegar=0.0, baking=0.0, washing=0.0, soda=DRY, gas=None, total=45.0):
    """The ideal pH of a cup with these millilitres in 45 mL. gas is the CO2 (mol/L) that is left when citric acid meets
    baking soda; without it, all carbonate stays in the water."""
    carbon, sodium = (B * baking + soda * washing) / total, (B * baking + 2 * soda * washing) / total
    (a, b, d), (k1, k2) = CITRIC, CARBONIC

    def excess(x):                                     # the positive charge less the negative one, at pH = -x
        h = 10 ** x
        cit = (a * h * h + 2 * a * b * h + 3 * a * b * d) / (h ** 3 + a * h * h + a * b * h + a * b * d)
        if gas is None:
            carb = carbon * (k1 * h + 2 * k1 * k2) / (h * h + k1 * h + k1 * k2)
        else:
            carb = gas * (k1 / h + 2 * k1 * k2 / h / h)
        return h + sodium - KW / h - C * citric / total * cit - 0.83 * vinegar / total * KA / (h + KA) - carb
    return -root(excess, -14, 0)


def between(**cup):
    """The mean for the two kinds of washing soda that a shop can sell."""
    return (cup_ph(soda=DRY, **cup) + cup_ph(soda=WET, **cup)) / 2


# name, and the pH that we expect: computed, or from a source for lemon juice (fda2007, thinned), sparkling water and tap
# water (reddy2016)
CUPS = (("20 citric acid", cup_ph(citric=20)), ("10 lemon juice", 2.6), ("10 vinegar", cup_ph(vinegar=10)),
        ("1 vinegar", cup_ph(vinegar=1)), ("4 citric acid, 3 baking soda", cup_ph(citric=4, baking=3, gas=0.01)),
        ("45 sparkling water", 5.1), ("4 citric acid, 6 baking soda", cup_ph(citric=4, baking=6, gas=0.01)),
        ("tap water", 7.2), ("10 baking soda", cup_ph(baking=10)), ("5 baking soda, 2 washing soda", between(baking=5, washing=2)),
        ("3 baking soda, 10 washing soda", between(baking=3, washing=10)), ("20 washing soda", between(washing=20)))
PLAN = [round(p, 1) for _, p in CUPS]
assert PLAN == [2.0, 2.6, 2.7, 3.3, 4.6, 5.1, 6.5, 7.2, 8.3, 9.6, 10.5, 11.7], PLAN
UNKNOWN = between(baking=8, washing=1)
assert round(UNKNOWN, 1) == 9.1, UNKNOWN


def hue(colour):
    """The hue in degrees of a colour '#RRGGBB' of the page."""
    r, g, b = (int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5))
    return 360 * colorsys.rgb_to_hsv(r, g, b)[0]


NODES = [(2.5, "red"), (4.0, "pink"), (6.25, "purple"), (8.0, "blue"), (9.5, "green"), (11.25, "yellow")]


def _mix(ph, values):
    """The value at this pH on the broken line through the middles of the six colours; flat outside them."""
    xs = [x for x, _ in NODES]
    ph = min(max(ph, xs[0]), xs[-1])
    k = max(i for i in range(len(xs) - 1) if xs[i] <= ph)
    t = (ph - xs[k]) / (xs[k + 1] - xs[k])
    return tuple((1 - t) * p + t * q for p, q in zip(values[k], values[k + 1], strict=True))


def model_hue(ph):
    return _mix(ph, [(hue(CABBAGE[w]),) for _, w in NODES])[0]


def shade(ph):
    """The colour of the juice in the drawing, with the hue of the model and the strength of the six shades."""
    sv = []
    for _, w in NODES:
        r, g, b = (int(CABBAGE[w][i:i + 2], 16) / 255 for i in (1, 3, 5))
        sv.append(colorsys.rgb_to_hsv(r, g, b)[1:])
    s, v = _mix(ph, sv)
    return "#" + "".join(f"{round(255 * q):02X}" for q in colorsys.hsv_to_rgb(model_hue(ph) / 360, s, v))


_rnd = random.Random(8)
HUES = [round(model_hue(p) + _rnd.gauss(0, 4)) for _, p in CUPS]          # degrees, with a scatter of 4
PAPER = [round(2 * (p + _rnd.gauss(0, 0.25))) / 2 for _, p in CUPS]       # read to half a step
HUE_X = round(model_hue(UNKNOWN) + _rnd.gauss(0, 4))
