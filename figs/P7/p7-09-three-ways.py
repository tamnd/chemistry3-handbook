"""P7, Chapter 9, fig:way-three-ways. An electrode that uses up its partner: what you see, what the particles do, what the symbols say."""

import math

from _p7 import GREY, STRUT, liquid, page, plate, vessel
from _p7_09 import crowd, metal, partner, water

from chb.figlib import FULL, figure


@figure("p7-09-three-ways", size=(FULL, 2.9), kind="drawing",
        alt="Three pictures side by side. The first: a metal plate stands in a glass of liquid. The second: a metal at the left, and dots in the liquid beside it. Close to the "
            "metal there are few dots, far away many. An arrow to the left stands for the partner that comes. The third: a curve of the concentration begins at zero at the metal, rises and "
            "ends flat at the value c star.")
def ways(c):
    page(c, FULL, 2.9)
    low, high = 1.5, 6.3
    liquid(c, 0.5, 1.5, 3.7, 5.2)
    plate(c, 1.9, 2.3, 2.3, 6.4)
    vessel(c, 0.5, 1.5, 3.7, 5.9)
    c.text((2.5, 5.95), STRUT + "plate", pos="right", gap=0)
    x0, x1 = 4.75, 8.75
    metal(c, x0, low, x0 + 0.45, high)
    water(c, x0 + 0.45, low, x1, high)
    for x, y in crowd(46, x0 + 0.62, low + 0.2, x1 - 0.15, high - 0.2, 0.31, 5, lambda p: min(1, 0.03 + 1.5 * p**1.6)):
        partner(c, x, y)
    c.arrow((x1 - 1.2, 0.98 + 0.25), (x0 + 0.6, 0.98 + 0.25), color=GREY, width=1.2)
    u0, u1 = 10.15, 13.1
    metal(c, u0 - 0.4, low, u0, high)
    c.segment((u0, low), (u1, low), width=0.8)
    c.segment((u0, 5.4), (u1, 5.4), color=GREY, width=0.8, dash="dashed")
    c.path([(u0 + 2.95 * k / 60, low + 3.9 * math.erf(2.0 * k / 60)) for k in range(61)], color="accent", width=2.3)
    c.text((u0 + 0.75, 5.4), r"$c^*$", pos="above", gap=2)
    c.text((u0 + 1.55, 3.4), r"$c(x)$", pos="right", gap=0)
    for x, words in ((2.1, "(a) what you see"), ((x0 + x1) / 2, "(b) what the particles do"), (11.5, "(c) what the symbols say")):
        c.text((x, 0.55), STRUT + words)
