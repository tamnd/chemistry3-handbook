"""P3, Chapter 11, fig:osm-two-shifts. One mole of particles in a kilogram of water, at both ends of the liquid."""

import math

from _p3_11 import BRINE, ICE, MW, R, STEAM, WATER, dot, page, rect, tint, words

from chb.figlib import WIDE, figure


@figure("p3-11-small-and-large-shift", size=(WIDE, 1.9), aspect="auto", kind="graph",
        alt="Two scales of temperature with the same step for one kelvin. The upper one shows that the freezing point goes 1.86 kelvin to the left of 0 degrees. The lower one shows that the boiling point goes 0.51 kelvin to the right of 100 degrees.")
def shifts(c):
    page(c, WIDE, 1.9)
    kf, kb = R * 273.15 ** 2 * MW / 6010, R * 373.12 ** 2 * MW / 40657
    assert round(kf, 2) == 1.86 and round(kb, 2) == 0.51
    one = 2.6                                           # centimetres for one kelvin
    for y, x0, d, k, name, ref, col in ((3.35, 7.6, -1, kf, "freezing", "0 °C", ICE), (1.0, 7.6, 1, kb, "boiling", "100 °C", STEAM)):
        c.segment((1.9, y), (10.3, y), color="muted", width=0.9)
        n0, n1 = math.ceil((1.9 - x0) / one), math.floor((10.3 - x0) / one)
        for n in range(n0, n1 + 1):
            c.segment((x0 + n * one, y - 0.12), (x0 + n * one, y + 0.12), color="muted", width=0.9)
        a, b = sorted((x0, x0 + d * k * one))
        rect(c, a, y - 0.16, b, y + 0.16, tint(BRINE, 0.35), BRINE, 0.8)
        dot(c, (x0, y), WATER, 0.1)
        words(c, x0, y - 0.55, ref, WATER)
        words(c, (a + b) / 2, y + 0.55, f"{k:.2f} K", BRINE)
        words(c, 0.2, y, name, col, pos="right")
    words(c, (x0 - 2 * one + x0 - one) / 2, 0.45, "1 K", "mutedtext", size="footnotesize")
