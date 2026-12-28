"""P8, Chapter 10, fig:stl-spin. A grain at rest and in a turning tube."""

import math

from _p8_10 import BACK, RED, STRUT, WATER, arrow, grain, page, tint, words

from chb.figlib import figure


@figure("p8-10-spin-it", size=(5.3, 2.7), kind="drawing",
     alt="Left a tube stands upright, and a short arrow on a grain points down: 114 days for 10 cm. Right a tube lies flat at the end of an arm that turns about an axis, and a long broken arrow on the grain points outward: 2.7 hours for 10 cm.")
def spin_it(c):
    page(c, 5.3, 2.7)
    c.polygon([(1.3, 1.9), (1.5, 1.6), (2.1, 1.6), (2.3, 1.9), (2.3, 5.2), (1.3, 5.2)], fill=tint(WATER, 0.86), color=None, width=0, layer=BACK)
    c.path([(1.3, 5.6), (1.3, 1.9), (1.5, 1.6), (2.1, 1.6), (2.3, 1.9), (2.3, 5.6)], color="ink", width=1.4)
    grain(c, 1.8, 4.2, 0.16)
    arrow(c, (1.8, 4.0), (1.8, 3.5), RED, 2.0)
    c.text((2.5, 3.8), STRUT + "1 $g$", pos="right", color=RED, gap=0)
    words(c, 2.0, 0.9, "10 cm in 114 days")
    X = 5.6
    c.circle((X, 3.6), 0.16, fill="ink", color="ink")
    c.path([(X + 1.0 * math.cos(t / 20), 3.6 + 1.0 * math.sin(t / 20)) for t in range(12, 100)], color="ink", width=1.3, arrow="->")
    c.segment((X, 3.6), (7.3, 3.6), color="ink", width=1.8)
    c.polygon([(7.3, 3.1), (11.3, 3.1), (11.6, 3.3), (11.6, 3.9), (11.3, 4.1), (7.3, 4.1)], fill=tint(WATER, 0.86), color=None, width=0, layer=BACK)
    c.path([(7.3, 4.1), (11.3, 4.1), (11.6, 3.9), (11.6, 3.3), (11.3, 3.1), (7.3, 3.1), (7.3, 4.1)], color="ink", width=1.4)
    grain(c, 8.2, 3.6, 0.16)
    c.segment((8.4, 3.6), (9.4, 3.6), color=RED, width=2.0)
    for x in (9.4, 9.55):
        c.segment((x - 0.07, 3.4), (x + 0.07, 3.8), color=RED, width=1.2)
    arrow(c, (9.55, 3.6), (10.8, 3.6), RED, 2.0)
    words(c, 9.6, 4.5, "1000 $g$ outward", colour=RED)
    words(c, X, 5.0, "axis")
    words(c, 9.4, 0.9, "10 cm in 2.7 hours")
