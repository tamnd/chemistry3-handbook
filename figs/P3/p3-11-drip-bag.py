"""P3, Chapter 11, fig:osm-drip. A bag of hospital salt water and its numbers."""

import math

from _p3_11 import BRINE, R, SALT_WATER, STEEL, lna, page, rect, words

from chb.figlib import WIDE, figure


@figure("p3-11-drip-bag", size=(WIDE, 2.9), aspect="auto", kind="drawing",
        alt="A clear bag of salt water hangs on a hook, with a tube below. Beside it a list for one litre: 9 grams of salt, 0.154 moles of salt, 0.308 moles of ions, freezes at minus 0.53 degrees, osmotic pressure 7.3 bar at 37 degrees, as much as 73 metres of water.")
def drip(c):
    page(c, WIDE, 2.9)
    n = 9 / 58.44
    bar = -R * 310.15 * lna(0.53) / 18.136e-6 / 1e5
    assert round(n, 3) == 0.154 and round(2 * n, 3) == 0.308 and round(bar, 1) == 7.3, bar
    metres = bar * 1e5 / 9.81 / 1000
    assert 72 < metres < 76 and math.pi, metres
    x = 2.2
    c.path([(x - 1.6, 7.0), (x + 0.15, 7.0), (x + 0.15, 6.65), (x, 6.5)], color=STEEL, width=3.0)
    c.path([(x - 1.0, 6.2), (x + 1.0, 6.2), (x + 1.15, 5.9), (x + 1.15, 2.6), (x + 0.6, 2.0), (x - 0.6, 2.0), (x - 1.15, 2.6), (x - 1.15, 5.9)], closed=True, fill="white", color="ink", width=1.4)
    c.path([(x - 1.15, 5.3), (x + 1.15, 5.3), (x + 1.15, 2.6), (x + 0.6, 2.0), (x - 0.6, 2.0), (x - 1.15, 2.6)], closed=True, fill=SALT_WATER, color=BRINE, width=0.8)
    c.circle((x, 6.4), 0.14, n=24, fill="white", color="ink", width=1.0)
    rect(c, x - 0.16, 1.55, x + 0.16, 2.0, STEEL, "ink", 0.8)
    c.path([(x, 1.55), (x, 1.1), (x + 0.3, 0.7), (x + 0.2, 0.3)], color="ink", width=1.6, smooth=True)
    words(c, x, 4.2, "salt water")
    words(c, x, 3.6, "1 L")
    for k, (a, b) in enumerate((("salt", "9 g"), ("moles of salt", "0.154 mol"), ("moles of ions", "0.308 mol"), ("freezes at", "−0.53 °C"), (r"osmotic pressure at 37 °C", "7.3 bar"), ("as deep in a lake as", "73 m"))):
        y = 6.35 - 1.05 * k
        words(c, 4.1, y, a, "mutedtext", pos="right")
        words(c, 10.5, y, b, BRINE, pos="left")
        c.segment((4.1, y - 0.5), (10.5, y - 0.5), color="light", width=0.7)
