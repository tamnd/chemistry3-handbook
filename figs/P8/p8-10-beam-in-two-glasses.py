"""P8, Chapter 10, fig:stl-beam. One beam through a solution and a colloid."""

import math
import random

from _p8_10 import FILL, ORANGE, WATER, arrow, crowd, grains, page, tint, vessel, words

from chb.figlib import figure


@figure("p8-10-beam-in-two-glasses", size=(5.3, 2.7), kind="drawing",
     alt="A lamp on the left sends a beam through two glasses in a row. In the left glass no path is to be seen, and only two thin dotted lines show where the beam goes. In the right glass the path is bright, and thin arrows leave it to all sides. One of them reaches an eye above.")
def beam_in_two_glasses(c):
    page(c, 5.3, 2.7)
    c.polygon([(0.5, 2.4), (1.3, 2.4), (1.6, 2.65), (1.6, 3.05), (1.3, 3.3), (0.5, 3.3)], fill=tint("ink", 0.8), color="ink", width=1.1)
    words(c, 1.0, 1.95, "lamp")
    for x0 in (2.8, 7.9):
        vessel(c, x0, 1.0, 3.4, 4.0, 3.5, WATER, 0.88)
    for y in (2.7, 3.0):
        for a, b in ((1.65, 7.9),):
            c.segment((a, y), (b, y), color="muted", width=0.8, dash="dotted")
    c.polygon([(7.93, 2.7), (11.27, 2.7), (11.27, 3.0), (7.93, 3.0)], fill=tint("#F59E0B", 0.35), color=None, width=0, layer=FILL)
    for y in (2.7, 3.0):
        c.segment((11.3, y), (12.9, y), color="muted", width=0.8, dash="dotted")
    rng = random.Random(6)
    grains(c, [q for q in crowd(rng, 60, 8.05, 11.15, 1.1, 4.4, apart=0.3)], 0.05)
    for k, x in enumerate((8.3, 8.9, 9.5, 10.1, 10.7)):
        for s in (1, -1):
            a = math.radians((60, 100, 75, 120, 85)[k])
            q = (x, 2.85 + 0.17 * s)
            c.path([q, (q[0] + 0.75 * math.cos(a), q[1] + s * 0.75 * math.sin(a))], color=ORANGE, width=1.1, arrow="->")
    c.path([(9.55, 3.05), (9.55, 5.35)], color=ORANGE, width=1.4, arrow="->")
    c.path([(9.0, 5.75), (9.55, 6.1), (10.1, 5.75), (9.55, 5.45), (9.0, 5.75)], color="ink", width=1.3, smooth=True)
    c.circle((9.55, 5.76), 0.14, fill="ink", color="ink")
    words(c, 4.5, 0.5, "sugar in water")
    words(c, 9.6, 0.5, "colloid")
    words(c, 4.5, 5.6, "no path from the side")
