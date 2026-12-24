"""P7, Chapter 4, fig:lay-water-that-cannot-turn. Free molecules turn with the field, held ones do not."""

import random

from _p7 import ANION, CATION, STRUT, page, tint
from _p7_04 import metal, water

from chb.figlib import FULL, figure

rng = random.Random(9)


@figure("p7-04-water-that-cannot-turn", size=(FULL, 2.45), kind="particles",
        alt="Two pictures. Left: twelve molecules of water between a plus wall and a minus wall. Most of them turn their hydrogen side to the minus wall. The "
            "arrow of the field that is left is thin. Right: six molecules in one column at the skin of a metal, turned in all directions. The arrow of the field is thick.")
def turn(c):
    page(c, FULL, 2.45)
    for x, ink in ((0.35, CATION), (6.0, ANION)):
        c.path([(x, 1.2), (x + 0.3, 1.2), (x + 0.3, 5.0), (x, 5.0)], closed=True, width=0.7, fill=tint(ink, 0.55))
        for k in range(4):
            y = 1.65 + 0.95 * k
            c.segment((x + 0.06, y), (x + 0.24, y), width=1.0)
            if ink == CATION:
                c.segment((x + 0.15, y - 0.09), (x + 0.15, y + 0.09), width=1.0)
    for j in range(4):
        for k in range(3):
            water(c, 1.45 + 1.22 * j, 1.8 + 1.2 * k, rng.uniform(-65, 65), 0.5)
    c.arrow((1.5, 5.45), (5.2, 5.45), width=0.7)
    c.text((3.35, 5.5), STRUT + "the field that is left: weak", pos="above", gap=1)
    c.text((3.35, 0.55), STRUT + "in the middle of the water")
    metal(c, 7.7, 1.0, 9.1, 5.15)
    for k in range(5):
        y = 1.45 + 0.8 * k
        water(c, 9.52, y, (100, -75, 130, -110, 65)[k], 0.42)
        c.segment((8.75, y), (8.97, y), width=1.0)
        c.segment((8.86, y - 0.11), (8.86, y + 0.11), width=1.0)
    c.segment((9.98, 1.0), (9.98, 5.15), width=0.8, dash="dashed")
    c.arrow((9.1, 5.45), (10.0, 5.45), width=2.6)
    c.text((9.55, 5.5), STRUT + "the field: strong", pos="above", gap=1)
    c.text((10.2, 3.3), STRUT + "held by the metal,", pos="right", gap=0)
    c.text((10.2, 2.85), STRUT + "they turn less", pos="right", gap=0)
    c.text((9.55, 0.55), STRUT + "at the metal")
