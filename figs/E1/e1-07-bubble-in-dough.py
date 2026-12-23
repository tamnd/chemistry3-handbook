"""E1, Chapter 7, fig:bak-bubble-in-dough. The way of the carbon dioxide from a yeast cell into a bubble of air, as a scheme."""

import random

from _e1_07 import CRUST, DOUGH, STARCH, oval, page

from chb.figlib import BACK, FILL, FULL, figure, tint
from chb.figlib import chem as ch

H = 2.54
CELL = "#0F6868"
BUBBLE, R = (10.3, 3.5), 2.35


@figure("e1-07-bubble-in-dough", size=(FULL, H), kind="particles",
        alt="A brown field of dough with grey grains of starch. On the left lies a yeast cell. Molecules of carbon dioxide go from it along a crooked line to a large white "
            "bubble on the right, which already holds nitrogen, oxygen and some carbon dioxide.")
def bubble_in_dough(c):
    page(c, FULL, H, 0.38)
    c.path([(0.1, 0.4), (13.35, 0.4), (13.35, 6.75), (0.1, 6.75)], closed=True, color=None, fill=tint(DOUGH, 0.72), layer=BACK)
    c.circle(BUBBLE, R, color=CRUST, width=1.4, fill="white", layer=FILL)
    c.path(oval(2.2, 3.2, 1.25, 0.95), closed=True, color=CELL, width=1.4, fill=tint(CELL, 0.8), layer=FILL)
    c.path(oval(3.45, 4.05, 0.5, 0.45), closed=True, color=CELL, width=1.2, fill=tint(CELL, 0.8), layer=FILL)
    c.text((2.2, 3.2), "yeast", color=CELL)
    for x, y, a in ((1.3, 5.7, 0.55), (4.6, 6.0, 0.45), (6.8, 5.9, 0.5), (1.1, 1.2, 0.45), (3.6, 1.1, 0.6), (6.9, 1.2, 0.5), (12.7, 6.2, 0.35), (12.8, 0.95, 0.35)):
        c.path(oval(x, y, a, 0.75 * a), closed=True, color=STARCH, width=0.8, fill=tint(STARCH, 0.75), layer=FILL)
    c.text((3.6, 1.1), "starch", color="mutedtext")
    way = [(3.55, 3.0), (4.4, 2.5), (4.9, 3.5), (5.6, 4.4), (6.2, 3.6), (6.9, 3.0), (7.4, 3.6), (8.0, 3.6)]
    c.path(way, color="ink", width=0.8, dash="dashed", arrow="->")
    for (x, y), turn in zip(((4.4, 2.5), (5.6, 4.4), (6.9, 3.0)), (20, 70, -30), strict=True):
        ch.molecule(c, (x, y), "CO2", 0.2, turn)
    rnd = random.Random(4)
    for s, x, y in (("N2", 9.6, 4.9), ("N2", 11.6, 4.3), ("O2", 9.3, 2.3), ("N2", 10.9, 2.0), ("CO2", 10.0, 3.6), ("CO2", 11.6, 3.0)):
        ch.molecule(c, (x, y), s, 0.2, rnd.uniform(0, 180))
    c.text((10.9, 5.25), "a bubble", color="mutedtext")
    c.text((5.2, 5.2), "carbon dioxide", color="ink")
