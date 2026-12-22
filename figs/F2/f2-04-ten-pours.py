"""F2, Chapter 4, fig:wei-ten-pours. Ten pours of a jug, each weighed, with the ten numbers on a list."""

import math

from _f2_04 import PUSH, STEEL, WATER, display, hand, jug, scale, tint
from _f2_04_pours import POURS

from chb.figlib import FULL, figure


@figure("f2-04-ten-pours", size=(FULL, 2.55), kind="drawing",
        alt="On the left a measuring jug with water at its line for 100 millilitres, an eye that looks at it from above and a hand at "
            "the handle. In the middle a glass of water on a kitchen scale that shows 95 grams. On the right a sheet with ten "
            "numbers: " + ", ".join(str(p) for p in POURS) + ".")
def ten_pours(c):
    hand(c, (2.3, 1.62), 0, 0.62)
    jug(c, 0, 0, w=2.6, h=2.9, level=0.6, marks=3)
    c.text((-1.75, 1.74), "100 mL", pos="left", gap=0)
    c.path([(-1.7, 1.74), (-1.3, 1.74)], color="muted", width=0.6, arrow="->")
    # an eye above the level of the water
    lid = [0.19 * math.sin(math.pi * i / 12) for i in range(13)]
    xs = [-3.37 + 0.74 * i / 12 for i in range(13)]
    c.path([(x, 2.95 + z) for x, z in zip(xs, lid, strict=True)] + [(x, 2.95 - z) for x, z in list(zip(xs, lid, strict=True))[::-1]],
           width=0.9, fill="white", closed=True)
    c.circle((-2.93, 2.95), 0.13, fill=tint(STEEL, 0.2), width=0.6)
    c.path([(-2.55, 2.85), (-1.35, 1.86)], color="muted", width=0.7, dash="dashed")
    x = 6.0
    top = scale(c, x, 0, f"{POURS[0]} g", w=3.2, h=0.95)
    c.path([(x - 0.6, top), (x + 0.6, top), (x + 0.68, top + 1.2), (x - 0.68, top + 1.2)], closed=True, color=None, fill=tint(WATER, 0.7))
    c.segment((x - 0.68, top + 1.2), (x + 0.68, top + 1.2), color=WATER, width=0.9)
    c.path([(x - 0.75, top + 1.75), (x - 0.6, top), (x + 0.6, top), (x + 0.75, top + 1.75)], width=1.0)
    x0 = 8.6
    c.polygon([(x0, -0.1), (x0 + 2.9, -0.1), (x0 + 2.9, 3.35), (x0, 3.35)], fill="white", width=0.8)
    c.text((x0 + 1.45, 3.0), "ten pours", color=PUSH)
    for i, g in enumerate(POURS):
        a, b = divmod(i, 5)
        c.text((x0 + 0.8 + 1.35 * a, 2.42 - 0.53 * b), f"{g} g")
