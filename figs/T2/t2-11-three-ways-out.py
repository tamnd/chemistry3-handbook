"""T2, Chapter 11, fig:scd-three-ways-out. The energy for one kilogram of water in four ways, on an axis with powers of ten."""

import math

from _t2 import BACK, GREY, HEAT, WATER, page, tint, words
from _t2_01 import rect
from chb.figlib import FULL, figure


@figure("t2-11-three-ways-out", size=(FULL, 2.7), kind="graph",
        alt="Four bars on an axis from a ten-thousandth to ten megajoules. The bar of the press ends at half a thousandth. The bars"
            " of five pans, of evaporating once and of the dryer end at 0.45, 2.4 and 4.3.")
def views(c):
    page(c, FULL, 2.7)
    at = lambda v: 3.9 + 1.5 * (math.log10(v) + 4)
    for p, t in ((-4, "0.0001"), (-3, "0.001"), (-2, "0.01"), (-1, "0.1"), (0, "1"), (1, "10")):
        x = at(10**p)
        c.segment((x, 1.4), (x, 6.3), color=tint(GREY, 0.6), width=0.5, layer=BACK)
        words(c, x, 1.05, t)
    words(c, 7.7, 0.4, "MJ for 1 kg of water")
    work = 5.0e5 * 1.0e-3 / 1e6
    for i, (name, v, t, ink) in enumerate((("press it out, 5 bar", work, "0.0005", WATER), ("five pans in a row", 0.45, "0.45", HEAT), ("evaporate it once", 2.44, "2.4", HEAT), ("a dryer with air", 4.3, "4.3", HEAT))):
        y = 5.6 - 1.15 * i
        words(c, 3.7, y, name, pos="left")
        rect(c, at(1e-4), y - 0.32, at(v), y + 0.32, colour=ink, fill=ink, k=0.6)
        words(c, at(v) + 0.12, y, t, pos="right", colour=ink)
    assert round(2.44 / work, -3) == 5000
