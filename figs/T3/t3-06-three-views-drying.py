"""T3, Chapter 6, fig:nrj-three-views-drying. A wet cake seen, as molecules, and as two bars."""

import math

from _t3 import ENERGY, FILL, GREY, WATER, arrow, page, tint, words
from _t3_06 import molecule, rect
from chb.figlib import FULL, figure


@figure("t3-06-three-views-drying", size=(FULL, 2.7), kind="three-views",
        alt="Three pictures. Left, what you see: a grey heap in a flat dish, with a little steam above it. In the middle, the "
            "particles: molecules of water, a red ball with two white ones, close together below, and four of them flying away "
            "above. Right, the symbols: a short bar for the warming of one kilogram of water, 0.33 megajoules, and a long bar for "
            "the boiling, 2.26 megajoules.")
def views(c):
    page(c, FULL, 2.7)
    for x, t in ((2.2, "what you see"), (6.73, "the particles"), (11.3, "the symbols")):
        words(c, x, 6.45, t, colour=GREY)
    for x in (4.45, 9.05):
        c.segment((x, 0.4), (x, 6.5), color="light", width=0.8)
    c.path([(0.6, 1.9), (0.85, 1.3), (3.55, 1.3), (3.8, 1.9)], color="ink", width=1.6)
    c.polygon([(0.95, 1.4), (3.45, 1.4), (3.65, 1.9), (3.0, 2.5), (2.4, 2.95), (1.9, 2.85), (1.3, 2.4), (0.75, 1.9)], fill=tint(GREY, 0.55), color=GREY, width=1.0, layer=FILL)
    for x in (1.5, 2.2, 2.9):
        c.path([(x + 0.12 * math.sin(k / 2.2), 3.35 + 0.1 * k) for k in range(15)], color=WATER, width=1.0)
    words(c, 2.2, 0.65, "it gets lighter")
    for r in range(4):
        for k in range(8):
            molecule(c, 5.0 + 0.5 * k + 0.12 * (r % 2), 0.75 + 0.46 * r, 47 * k + 83 * r)
    for x, y, q in ((5.4, 4.2, 100), (6.5, 5.3, 20), (7.3, 4.0, 210), (8.3, 5.1, 300)):
        molecule(c, x, y, q)
        arrow(c, [(x, y - 1.05), (x, y - 0.3)], colour=WATER)
    rect(c, 10.0, 1.3, 10.7, 1.3 + 0.334 * 1.75, ENERGY, ENERGY, 0.45, 0.7)
    rect(c, 11.9, 1.3, 12.6, 1.3 + 2.257 * 1.75, ENERGY, ENERGY, 0.45, 0.7)
    c.segment((9.5, 1.3), (13.1, 1.3), color="ink", width=1.0)
    words(c, 10.35, 2.2, "0.33")
    words(c, 12.25, 5.6, "2.26")
    words(c, 10.35, 0.85, "warm")
    words(c, 12.25, 0.85, "boil")
    words(c, 11.3, 0.35, "MJ for 1 kg of water", colour=GREY)
