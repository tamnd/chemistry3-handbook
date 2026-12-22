"""F1, Chapter 6, fig:var-prob-thermometer. A flask of gas as a thermometer: in ice, water and vapour, and in boiling water."""

import math

from _f1_06 import HOLD_V
from _f1_06f import GAS

from chb.figlib import BACK, FULL, figure, tint

PT, TT, PX = 1000.0, 273.16, 1366.0
assert (round(PT / TT, 3), round(PX * TT / PT, 1)) == (3.661, 373.1)


def gauge(c, x, y, text, turn):
    c.circle((x, y), 0.62, fill="white", color="ink", width=1.0)
    for k in range(9):
        a = math.radians(225 - 270 * k / 8)
        c.segment((x + 0.47 * math.cos(a), y + 0.47 * math.sin(a)), (x + 0.57 * math.cos(a), y + 0.57 * math.sin(a)), width=0.6)
    a = math.radians(225 - 270 * turn)
    c.segment((x, y), (x + 0.42 * math.cos(a), y + 0.42 * math.sin(a)), color=HOLD_V, width=1.6)
    c.text((x + 0.8, y), text, pos="right", gap=0, color=HOLD_V)


@figure("f1-06-prob-thermometer", size=(FULL, 2.3), kind="apparatus",
        alt="The same closed glass bulb of gas in two baths. On the left the bath is water with pieces of ice, and the gauge on the "
            "bulb shows 1000.0 millibar. On the right the water boils, and the gauge shows 1366 millibar.")
def thermometer(c):
    for x, text, turn, name in ((2.6, "1000.0 mbar", 0.5, "ice, water and vapour: 273.16 K"), (11.4, "1366 mbar", 0.683, "boiling water: ? K")):
        c.polygon([(x - 2.0, 0.0), (x + 2.0, 0.0), (x + 2.0, 2.45), (x - 2.0, 2.45)], fill=tint(GAS, 0.72), color="none", width=0, layer=BACK)
        c.path([(x - 2.0, 3.0), (x - 2.0, 0.0), (x + 2.0, 0.0), (x + 2.0, 3.0)], width=1.0)
        c.segment((x - 2.0, 2.45), (x + 2.0, 2.45), color=GAS, width=1.0)
        c.path([(x - 0.1, 3.75), (x - 0.1, 1.95)], width=0.9)
        c.path([(x + 0.1, 3.75), (x + 0.1, 1.95)], width=0.9)
        c.circle((x, 1.15), 0.82, fill="white", color="ink", width=1.0)
        c.polygon([(x - 0.09, 1.9), (x + 0.09, 1.9), (x + 0.09, 2.1), (x - 0.09, 2.1)], fill="white", color="none", width=0)
        gauge(c, x, 4.35, text, turn)
        c.text((x, -0.5), name, pos="center")
    for a, b, k in ((-1.55, 2.2, 10), (1.4, 2.25, -14), (1.62, 1.75, 25), (-1.35, 1.72, -8)):
        r = math.radians(k)
        q = [(2.6 + a + 0.28 * u * math.cos(r) - 0.2 * v * math.sin(r), b + 0.28 * u * math.sin(r) + 0.2 * v * math.cos(r)) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        c.polygon(q, fill="white", color=GAS, width=0.9)
    for a, b, r in ((-1.5, 0.4, 0.09), (-1.3, 1.1, 0.12), (-1.6, 1.8, 0.15), (1.35, 0.6, 0.1), (1.6, 1.3, 0.13), (1.25, 2.0, 0.15), (-1.1, 2.15, 0.13)):
        c.circle((11.4 + a, b), r, fill="white", color=GAS, width=0.8)
