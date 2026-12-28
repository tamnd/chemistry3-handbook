"""T3, Chapter 1, fig:www-where-the-gas-ends. The gas leaves the can, stays whole for decades, and light breaks it in the ozone layer."""

import math

from _t3 import BACK, GREY, MASS, ROUND, WATER, arrow, page, tint, words
from _t3_01 import EARTH, rect
from chb.figlib import FULL, figure


@figure("t3-01-where-the-gas-ends", size=(FULL, 3.2), kind="drawing",
        alt="Three levels. At the bottom a spray can and a refrigerator let out molecules. Above them the air, where the molecules "
            "stay whole and an arrow with a wavy path climbs. At the top a violet band, the layer of ozone from 15 to 30 km, where "
            "a ray of light breaks a molecule and one chlorine atom flies off.")
def views(c):
    page(c, FULL, 3.2)
    rect(c, 0.2, 0.3, 13.2, 1.95, None, EARTH, 0.85, 0, layer=BACK)
    rect(c, 0.2, 1.95, 13.2, 5.75, None, WATER, 0.93, 0, layer=BACK)
    rect(c, 0.2, 5.75, 13.2, 7.9, None, ROUND, 0.85, 0, layer=BACK)
    rect(c, 1.2, 0.6, 1.75, 1.6, MASS, MASS, 0.7)
    rect(c, 1.35, 1.6, 1.6, 1.8, MASS, MASS, 0.4)
    rect(c, 2.6, 0.6, 3.4, 1.85, MASS, MASS, 0.8)
    c.segment((2.6, 1.4), (3.4, 1.4), color=MASS, width=1.0)


    def gas(x, y, broken=False):
        c.circle((x, y), 0.13, fill="#374151", color="#374151", width=0.4)
        for a in (45, 135, 225, 315):
            if broken and a == 45:
                continue
            ink = "#4D7C0F" if a < 180 else "#B45309"
            c.circle((x + 0.2 * math.cos(math.radians(a)), y + 0.2 * math.sin(math.radians(a))), 0.1, fill=tint(ink, 0.4), color=ink, width=0.6)


    for x, y in ((1.2, 3.0), (3.6, 3.0), (2.6, 3.8), (4.5, 4.3), (3.7, 5.1), (5.6, 3.3), (6.1, 5.0)):
        gas(x, y)
    c.path([(1.9, 2.0), (3.0, 3.35), (4.9, 3.7), (6.6, 4.2), (7.6, 6.2)], color=GREY, width=1.4, smooth=True, arrow="->")
    gas(8.1, 6.7, broken=True)
    c.circle((8.75, 7.2), 0.12, fill=tint("#4D7C0F", 0.4), color="#4D7C0F", width=0.8)
    c.arrow((8.3, 6.88), (8.63, 7.12), color="#4D7C0F", width=1.0)
    arrow(c, [(6.3, 7.75), (7.75, 6.95)], "energy")
    words(c, 9.1, 7.2, "a chlorine atom is free", pos="right")
    words(c, 9.1, 6.35, "15 to 30 km: the ozone", pos="right", colour=ROUND)
    words(c, 7.6, 4.3, ["nothing attacks it:", "40 to 150 years"], pos="right")
    words(c, 5.0, 1.1, "the can and the refrigerator let it out", pos="right")
