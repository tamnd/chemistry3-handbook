"""T1, Chapter 8, Section 4. The dairy: the heat that goes round, and the thin band from outside. Widths in proportion."""

import math

from _t1 import ENERGY, arrow, page, tint, words
from _t1_08 import COLD, HOT, rect
from _t1_sankey import Bands

from chb.figlib import FULL, figure

H = 2.75
CP = 3.9
ALL, OUTSIDE = CP * 68, CP * 6.8
ROUND = ALL - OUTSIDE
WARM, COOL = 4 + 0.9 * 68, 72 - 0.9 * 68
assert (f"{ALL:.0f}", f"{OUTSIDE:.1f}", f"{ROUND:.1f}", f"{WARM:.1f}", f"{COOL:.1f}") == ("265", "26.5", "238.7", "65.2", "10.8")


@figure("t1-08-milk-warms-milk", size=(FULL, H), kind="drawing",
        alt="Milk of 4 degrees Celsius goes through an exchanger and leaves it with 65.2 degrees. A heater brings it to 72 degrees. The hot milk goes back through the exchanger and leaves with 10.8 degrees. A wide red band of 238.7 kilojoules for one kilogram goes from the hot milk to the cold milk inside. A thin band of 26.5 comes in from outside to the heater.")
def way(c):
    page(c, FULL, H)
    per = 130.0                                                  # kJ/kg for one centimetre
    s = Bands(c, per)
    y_cold, y_hot = 1.35, 5.05
    x0, x1 = 2.6, 7.4
    rect(c, x0, y_hot - 0.35, x1, y_hot + 0.35, width=1.1, fill=tint(HOT, 0.78))
    rect(c, x0, y_cold - 0.35, x1, y_cold + 0.35, width=1.1, fill=tint(COLD, 0.78))
    words(c, 1.75 + 3.25, y_hot + 0.75, "exchanger")
    # the wide band from the hot to the cold milk
    m, half = 5.0, ROUND / per / 2
    c.path([(m - half, y_hot - 0.35), (m + half, y_hot - 0.35), (m + half, y_cold + 0.85), (m + half + 0.25, y_cold + 0.85), (m, y_cold + 0.36),
            (m - half - 0.25, y_cold + 0.85), (m - half, y_cold + 0.85)], closed=True, color=ENERGY, width=0.6, fill=tint(ENERGY, 0.55))
    words(c, m, 3.45, [f"{ROUND:.1f}", "goes round"])
    # the ways of the milk
    arrow(c, [(1.35, y_cold), (x0, y_cold)], colour=COLD, width=1.5)
    arrow(c, [(x1, y_cold), (9.9, y_cold), (9.9, 2.6)], colour=HOT, width=1.5)
    rect(c, 9.0, 2.6, 10.8, 3.8, width=1.1, fill="white")
    words(c, 9.9, 3.2, "heater")
    arrow(c, [(9.9, 3.8), (9.9, y_hot), (x1, y_hot)], colour=HOT, width=1.5)
    arrow(c, [(x0, y_hot), (1.35, y_hot)], colour=COLD, width=1.5)
    words(c, 1.25, y_cold, "4 °C", pos="left")
    words(c, 8.6, y_cold - 0.4, f"{WARM:.1f} °C")
    words(c, 8.6, y_hot + 0.38, "72 °C")
    words(c, 1.25, y_hot, f"{COOL:.1f} °C", pos="left")
    s.band((13.0, 3.2), (10.8, 3.2), OUTSIDE, ENERGY)
    c.path([(10.95, 3.36), (10.8, 3.2), (10.95, 3.04)], color=ENERGY, width=1.0)
    words(c, 12.05, 3.75, f"{OUTSIDE:.1f}", colour=ENERGY)
    words(c, 12.05, 2.65, ["from", "outside"], colour=ENERGY)
    words(c, 11.75, 0.75, ["red bands: kJ for", "1 kg of milk"], colour="mutedtext")
    assert math
