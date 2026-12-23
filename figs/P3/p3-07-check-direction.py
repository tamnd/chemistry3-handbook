"""P3, Chapter 7, fig:pot-check-direction. For a question: water in a cloud at -5 °C in three places."""

import math

from _p3 import page
from _p3_07 import GIBBS, WATER, R, tint, words

from chb.figlib import WIDE, figure

COLOURS = "real"
KELVIN = 268.15
GAP = 6.01 * (1 - KELVIN / 273.15)                            # kJ/mol, ice under water, from the heat of melting
assert round(GAP, 2) == 0.11
AIR = 0.5                                                     # the air of the cloud lies between the two


@figure("p3-07-check-direction", size=(WIDE, 2.4), kind="energy-profile",
        alt="Three levels of the chemical potential of water in a cloud at minus 5 degrees Celsius: the unfrozen drop highest, "
            "the air in the middle, the snow crystal lowest.")
def check(c):
    page(c, WIDE, 2.4)
    c.arrow((0.7, 0.5), (0.7, 5.3), color=GIBBS, width=0.9)
    c.text((0.7, 5.3), "$\\mu$ of water", pos="above right", color=GIBBS, gap=1)
    ys = (4.0, 4.0 - AIR * 2.4, 1.6)
    for x, y in zip((2.3, 5.6, 8.9), ys, strict=True):
        c.segment((x - 1.0, y), (x + 1.0, y), color=GIBBS, width=2.4)
    c.circle((2.3, 4.55), 0.33, fill=tint(WATER, 0.6), color=WATER, width=0.9)
    words(c, (2.3, 3.65), "unfrozen drop")
    words(c, (5.6, ys[1] - 0.35), "air of the cloud")
    for k in range(6):                                         # a crystal of snow with six arms
        a = math.radians(60 * k)
        p, q = (8.9, 2.25), (8.9 + 0.45 * math.cos(a), 2.25 + 0.45 * math.sin(a))
        c.segment(p, q, color=WATER, width=1.1)
        m = (8.9 + 0.28 * math.cos(a), 2.25 + 0.28 * math.sin(a))
        for s in (-1, 1):
            b = a + s * math.radians(55)
            c.segment(m, (m[0] + 0.15 * math.cos(b), m[1] + 0.15 * math.sin(b)), color=WATER, width=0.9)
    words(c, (8.9, 1.25), "crystal of snow")
    assert R > 8
