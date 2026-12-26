"""T2, Chapter 8, fig:eqs-three-views-stage. A closed pot, the border between the phases, and the point on the curve for half and half."""

from _t2 import GREY, WATER
from _t2_08 import HEAVY, LIGHT, dot, page, pot, rect, square, vapour, words

from chb.figlib import FULL, figure

import random


@figure("t2-08-three-views-stage", size=(FULL, 2.95), kind="three-views",
        alt="Three panels. A closed pot with a boiling liquid and vapour above it. Molecules of two kinds, half and half in the "
            "liquid and five of seven in the vapour, with arrows in both directions at the border. The square with a curve and one "
            "point at 0.50 and 0.71.")
def views(c):
    page(c, FULL, 2.95)
    for x, name in ((2.0, "what you see"), (6.4, "what the molecules do"), (11.0, "what the curve says")):
        words(c, x, 7.0, name)
    pot(c, 0.7, 1.9, 2.6, 3.9, 0.5)
    for x, y in ((1.2, 2.3), (1.9, 2.8), (2.6, 2.4), (2.9, 3.2), (1.5, 3.2)):
        c.circle((x, y), 0.12, color=GREY, width=0.9, fill="#FFFFFF")
    words(c, 2.0, 4.9, "vapour")
    words(c, 2.0, 0.9, ["boils, and nothing", "gets out"])
    rng = random.Random(8)
    rect(c, 4.6, 1.45, 8.2, 3.6, colour=None, fill=WATER, k=0.9)
    c.polygon([(4.6, 1.45), (8.2, 1.45), (8.2, 5.8), (4.6, 5.8)], fill=None, color=GREY, width=0.9)
    low = [(4.95 + 0.58 * i + (0.29 if j % 2 else 0), 1.72 + 0.5 * j) for j in range(4) for i in range(6 - j % 2)]
    kinds = [LIGHT, HEAVY] * 11
    rng.shuffle(kinds)
    for p, k in zip(low, kinds, strict=True):
        c.circle(p, 0.17, fill=k, color=k, width=0.4)
    for p, k in zip(((5.0, 5.3), (5.9, 4.7), (6.6, 5.4), (7.3, 4.9), (7.8, 5.5), (5.3, 4.2), (7.75, 4.2)), (LIGHT, HEAVY, LIGHT, LIGHT, HEAVY,
            LIGHT, LIGHT), strict=True):
        c.circle(p, 0.17, fill=k, color=k, width=0.4)
    c.arrow((6.2, 3.35), (6.2, 4.2), color="ink", width=1.1)
    c.arrow((6.7, 4.2), (6.7, 3.35), color="ink", width=1.1)
    c.circle((4.85, 0.95), 0.12, fill=LIGHT, color=LIGHT, width=0.4)
    words(c, 5.05, 0.95, "A", pos="right")
    c.circle((5.75, 0.95), 0.12, fill=HEAVY, color=HEAVY, width=0.4)
    words(c, 5.95, 0.95, "B, an invented moment", pos="right")
    g = square(c, 9.6, 2.35, 3.4, ticks=[0, 0.5, 1])
    c.path([g(0.5, 0), g(0.5, vapour(0.5)), g(0, vapour(0.5))], color="ink", width=0.8, dash="dashed")
    dot(c, g(0.5, vapour(0.5)))
    words(c, *g(0.76, 0.3), ["0.50", "and 0.71"])
