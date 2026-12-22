"""F2, Chapter 4, fig:wei-bottle-twice. Weighing by difference from a closed bottle."""

import math

from _f2_04 import SOLID, STEEL, WATER, display, grains, jar, tint

from chb.figlib import FULL, figure

FIRST, SECOND = 24.8613, 22.7245
assert abs(FIRST - SECOND - 2.1368) < 1e-9


@figure("f2-04-bottle-twice", size=(FULL, 2.3), panels=3, kind="apparatus",
        alt="Three pictures. A: a closed bottle with powder in a balance with glass doors; the display shows 24.8613 grams. B: the open bottle is "
            "tilted over a beaker, and powder falls out. C: the closed bottle with less powder in the balance; the display shows 22.7245 grams.")
def bottle_twice(a, b, d):
    for c, level, m, cap in ((a, 0.7, FIRST, "closed bottle"), (d, 0.42, SECOND, "closed again")):
        c.view(-2.3, 2.3, -0.1, 4.3)
        c.rounded_rect(-1.9, 0, 1.9, 0.95, 0.1, fill=tint(STEEL, 0.72), width=0.9)
        display(c, 0, 0.47, 2.9, 0.62, f"{m:.4f} g")
        c.polygon([(-1.5, 0.95), (1.5, 0.95), (1.5, 3.7), (-1.5, 3.7)], fill=tint(WATER, 0.93), width=1.0)
        c.segment((0, 0.95), (0, 1.2), width=2.2, color=STEEL)
        c.rounded_rect(-0.8, 1.2, 0.8, 1.3, 0.05, fill=tint(STEEL, 0.4), width=0.7)
        jar(c, 0, 1.3, 0.9, 1.25, fill=level, lid=True)
        c.caption = cap
    b.view(-2.3, 2.3, -0.1, 4.3)
    b.path([(-0.95, 1.9), (-0.95, 0), (0.95, 0), (0.95, 1.9)], width=1.0)
    b.path([(-0.6, 0), (-0.3, 0.17), (0, 0.24), (0.35, 0.16), (0.65, 0)], closed=True, fill=tint(SOLID, 0.5), color=SOLID, width=0.6)
    t = math.radians(25)

    def at(u, v):
        return (0.15 + u * math.cos(t) - v * math.sin(t), 2.55 + u * math.sin(t) + v * math.cos(t))
    b.path([at(0.45, 0), at(1.25, 0), at(1.25, 0.62)], closed=True, fill=tint(SOLID, 0.55), color=None)
    b.path([at(0, 0), at(1.25, 0), at(1.25, 0.9), at(0, 0.9)], width=1.0)
    grains(b, [at(0.3, 0.05), at(0.12, 0.05), (0.08, 2.35), (0.12, 1.95), (0.02, 1.5), (0.1, 1.0), (0.04, 0.6)])
    b.caption = "powder out"
