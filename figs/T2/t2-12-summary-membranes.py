"""T2, Chapter 12, fig:mbr-summary-membranes. The four ideas of the chapter in one page."""

import math

from _t2 import MAIN, MARK, MOLECULES, WATER, hatch, page, pile, words
from _t2_01 import rect
from _t2_12 import CARBON, SALT, bed, cell, front, scatter

from chb.figlib import FULL, figure


@figure("t2-12-summary-membranes", size=(FULL, 3.4), kind="drawing",
        alt="Four small pictures. The least work: a mixed box and two sorted boxes with an arrow. The push: a piston presses sea "
            "water against a skin and fresh water comes out. The pile: a curve of salt that climbs to a wall. The front: a bed with "
            "full grains on the left and pale grains on the right.")
def views(c):
    page(c, FULL, 3.4)
    for x, y, name in ((3.3, 8.1, "the least work"), (10.1, 8.1, "the push"), (3.3, 3.75, "the pile"), (10.1, 3.75, "the front")):
        words(c, x, y, name)
    rng = scatter(5, 0.75, 5.6, 2.35, 7.2, 14, 0.33)
    rect(c, 0.6, 5.45, 2.5, 7.35, colour="ink", width=1.0, layer=MAIN)
    for i, p in enumerate(rng):
        c.circle(p, 0.1, fill=SALT if i % 2 else WATER, color=SALT if i % 2 else WATER, width=0.3, layer=MARK)
    c.arrow((2.75, 6.4), (3.75, 6.4), color="ink", width=1.6)
    for y0, ink, seed in ((6.5, WATER, 6), (5.45, SALT, 7)):
        rect(c, 4.0, y0, 5.9, y0 + 0.85, colour="ink", width=1.0, layer=MAIN)
        for p in scatter(seed, 4.18, y0 + 0.18, 5.72, y0 + 0.67, 7, 0.3):
            c.circle(p, 0.1, fill=ink, color=ink, width=0.3, layer=MARK)
    words(c, 3.3, 4.95, "$W \\ge W_\\text{min}$")
    cell(c, 8.2, 5.45, 4.2, 1.9, 60, 9, 1)
    words(c, 10.1, 4.95, "$J = A\\,(\\Delta p - \\Delta\\Pi)$")
    hatch(c, 5.3, 1.15, 5.7, 3.25)
    c.path([(0.9, 1.7), (2.9, 1.7), *[(2.9 + 2.4 * i / 40, 1.7 + 1.25 * (math.exp(1.2 * i / 40) - 1) / (math.exp(1.2) - 1)) for i in range(41)]], color=SALT, width=2.0)
    c.path([(0.9, 3.25), (0.9, 1.15), (5.3, 1.15)], color="ink", width=0.9)
    c.arrow((2.0, 2.6), (3.6, 2.6), color=WATER, width=1.4)
    words(c, 3.3, 0.55, "$c_\\text w \\approx c_\\text b\\,\\mathrm e^{J/k}$")
    bed(c, 7.6, 1.5, 12.6, 2.9, lambda s: front(s, 0.55, 0.22), r=0.14, up=False)
    c.arrow((6.7, 2.2), (7.5, 2.2), color=CARBON, width=1.5)
    c.arrow((9.3, 3.2), (11.0, 3.2), color=MOLECULES, width=1.5)
    words(c, 10.1, 0.55, "$w = N/(\\rho_\\text b\\,q)$")
