"""P8, Chapter 11, fig:dlv-zeta-where. The layer that goes along with the grain and the edge where the water slips"""

import math

from _p8_11 import BACK, GRAIN, RED, VIOLET, WATER, arrow, dot, grain, ion, page, sign, tint, words

from chb.figlib import figure


@figure("p8-11-zeta-where", size=(5.3, 2.75), kind="drawing",
     alt="A piece of a grain at the left with minus charges and a layer of plus ions on it. A dashed line stands a little outside. Left of it the water goes along with the grain, right of it the water slips. A curve of the potential falls from the surface, and its value at the dashed line is called zeta.")
def zeta_where(c):
    page(c, 5.3, 2.75)
    c.polygon([(0.1, 0.9), (2.2, 0.9), (2.2, 6.8), (0.1, 6.8)], fill=tint(GRAIN, 0.6), color=None, width=0, layer=BACK)
    c.polygon([(2.2, 0.9), (13.3, 0.9), (13.3, 6.8), (2.2, 6.8)], fill=tint(WATER, 0.92), color=None, width=0, layer=BACK)
    c.polygon([(2.2, 0.9), (3.9, 0.9), (3.9, 6.8), (2.2, 6.8)], fill=tint(WATER, 0.78), color=None, width=0, layer=BACK)
    c.segment((2.2, 0.9), (2.2, 6.8), color=GRAIN, width=1.8)
    c.segment((3.9, 0.9), (3.9, 6.8), color=VIOLET, width=1.4, dash="dashed")
    for j in range(9):
        sign(c, 1.95, 1.2 + 0.66 * j, -1, 0.15, width=1.4)
    for x, y in ((2.5, 1.5), (2.5, 2.8), (2.55, 6.3), (3.1, 2.2), (3.3, 1.3), (4.6, 1.6), (5.6, 1.2), (7.6, 1.5), (9.8, 1.25), (11.6, 1.6)):
        ion(c, x, y, 1, 0.15)
    for x, y in ((6.6, 1.65), (8.7, 1.7), (10.7, 1.3), (12.6, 1.2)):
        ion(c, x, y, -1, 0.15)
    f = lambda x: 2.5 + 3.6 * math.exp(-(x - 2.2) / 2.2)
    c.path([(2.2 + 0.1 * k, f(2.2 + 0.1 * k)) for k in range(108)], color=RED, width=2.2)
    c.segment((2.2, 2.5), (13.0, 2.5), color="mutedtext", width=0.6)
    dot(c, (3.9, f(3.9)), "dot", VIOLET, 0.1)
    arrow(c, (5.6, 5.35), (4.05, f(3.9) + 0.1), VIOLET)
    words(c, 5.7, 5.4, "the zeta potential", pos="right", colour=VIOLET)
    words(c, 6.1, 3.75, "size of the electric potential", pos="right", colour=RED, size="small")
    words(c, 1.0, 0.45, "grain", size="small")
    words(c, 3.05, 0.45, "goes along", size="small")
    words(c, 8.5, 0.45, "the water slips", size="small")
