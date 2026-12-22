"""F2, Chapter 7, fig:cry-three-in-a-bowl. Sand, salt and paper clips in one bowl, and the three parts with their masses."""

import math

from _f2_07 import SAND, STEEL, WATER, clip, display, dots, heap, tint

from chb.figlib import FULL, figure

IN = {"sand": 20.0, "salt": 10.0, "clips": 2.0}          # g, the masses of the milestone in the plan of the volume
assert sum(IN.values()) == 32.0


@figure("f2-07-three-in-a-bowl", size=(FULL, 2.3), kind="drawing",
        alt="On the left a bowl on a scale that shows 32.0 grams, with sand, white crystals of salt and three steel paper clips mixed in it. An arrow leads to three "
            "small dishes on the right: sand with 20.0 grams, salt with 10.0 grams, and paper clips with 2.0 grams.")
def bowl(c):
    c.view(-8, 18, -1.6, 9)
    c.rounded_rect(-6.4, 0, 2.4, 1.5, 0.2, fill=tint(STEEL, 0.72), width=0.9)
    display(c, -2, 0.75, 3.4, 0.95, "32.0 g")
    r, x0, y0 = 5.2, -2.0, 6.9                             # the bowl is a part of a circle
    arc = [(x0 + r * math.sin(math.radians(a)), y0 - r * math.cos(math.radians(a))) for a in range(-78, 79, 3)]
    top = y0 - r * math.cos(math.radians(52))
    wet = [(x0 + r * math.sin(math.radians(a)), y0 - r * math.cos(math.radians(a))) for a in range(-52, 53, 2)]
    c.path(wet, closed=True, color=None, fill=tint(SAND, 0.75))

    def inside(x, y):
        return y < top - 0.05 and math.dist((x, y), (x0, y0)) < r - 0.18
    dots(c, inside, (-7, 3, 1.6, top), 300, 0.13, 3)
    dots(c, inside, (-7, 3, 1.6, top), 60, 0.17, 5, WATER)
    c.path(arc, width=1.6)
    for p, a in (((-4.2, 3.7), 65), ((-1.6, 3.0), -40), ((0.6, 3.8), 80)):
        clip(c, p, 0.95, a)
    c.arrow((4.0, 3.6), (6.6, 3.6), width=1.4)
    for i, (name, m) in enumerate(IN.items()):
        x, y = 13.4, 6.4 - 3.3 * i
        c.path([(x - 3.3, y + 0.9), (x - 2.8, y), (x + 0.4, y), (x + 0.9, y + 0.9)], width=1.2)
        if name == "clips":
            for k in range(3):
                clip(c, (x - 2.2 + 1.0 * k, y + 0.75), 0.62, 78 - 24 * k)
        else:
            heap(c, x - 1.2, y + 0.05, 3.0 if name == "sand" else 2.2, None, SAND if name == "sand" else WATER)
        c.text((x + 1.5, y + 0.55), f"{name} {m:.1f} g", pos="right", gap=0)
