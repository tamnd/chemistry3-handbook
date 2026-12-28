"""P8, Chapter 11, fig:dlv-three-views. Little salt and much salt: the glass, the grains and the curve"""

import random

from _p8_11 import BLUE, MUD, ORANGE, WATER, Paper, arrow, clouded, grains, hill, page, tint, total, vessel, words

from chb.figlib import figure

import random


@figure("p8-11-three-views-forces", size=(5.3, 3.55), kind="three-views",
     alt="Six pictures in two rows. With little salt the glass is brown, the grains stand apart with thick clouds, and the energy has a high hill. With much salt the glass is clear with mud on its floor, the grains stick together with thin clouds, and the energy has no hill above zero.")
def three_views_forces(c):
    page(c, 5.3, 3.55)
    rng = random.Random(4)
    for x, t in ((2.1, "what one sees"), (6.5, "what the grains do"), (11.0, "the energy")):
        words(c, x, 8.7, t, size="small")
    for k, (y, salt, i) in enumerate(((4.7, "little salt", 0.01), (0.55, "much salt", 0.3))):
        words(c, 0.12, y + 3.55, salt, pos="right", size="small", colour="mutedtext")
        vessel(c, 1.3, y, 1.7, 3.0, 2.6, MUD if k == 0 else WATER, 0.45 if k == 0 else 0.88)
        if k == 1:
            c.polygon([(1.3, y), (3.0, y), (3.0, y + 0.32), (1.3, y + 0.38)], fill=tint(MUD, 0.3), color=MUD, width=0.6)
        if k == 0:
            for u, v in ((5.2, 2.3), (7.7, 2.45), (6.4, 0.75)):
                clouded(c, u, y + v, 0.42, 0.42, n=6)
        else:
            for u, v in ((5.75, 1.0), (6.62, 1.12), (6.1, 1.8), (6.97, 1.92), (7.5, 1.2)):
                clouded(c, u, y + v, 0.42, 0.08, n=6)
            arrow(c, (6.55, y + 0.48), (6.55, y + 0.02), "ink")
        p = Paper(c, (9.2, 13.2), (y + 0.1, y + 3.0), (0, 10), (-25, 50))
        c.segment(p.at(0, 0), p.at(10, 0), color="mutedtext", width=0.7)
        c.segment(p.at(0, -25), p.at(0, 50), width=0.8)
        p.curve(lambda h: total(h, i), 0.2, 10, 300, color="ink", width=2.0)
        words(c, 13.2, y + 0.75, "gap", pos="left", size="small", colour="mutedtext")
    words(c, 11.7, 7.1, "a high hill", size="small", colour=ORANGE)
    words(c, 11.7, 2.4, "no hill in the way", size="small", colour=BLUE)
