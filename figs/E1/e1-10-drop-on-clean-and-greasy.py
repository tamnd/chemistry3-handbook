"""E1, Chapter 10, fig:glu-drop-on-clean-and-greasy. The same drop on clean glass and on greasy glass."""

import math

from _e1_10 import FAT, GLUE, GLUE_EDGE, area, ground, hills, page, tint, words

from chb.figlib import FULL, figure


@figure("e1-10-drop-on-clean-and-greasy", size=(FULL, 2.1), kind="drawing",
        alt="Two drops on a rough ground, cut through. On clean glass the drop is wide and flat, and it fills each valley under it. On greasy glass the ground has a thin brown skin, the drop is "
            "narrow and nearly round, it rests on the tops of the hills, and there is white air in the valleys under it.")
def drops(c):
    page(c, FULL, 2.1)
    flat, wide = 1.05, 2.55
    size = 4 / 3 * flat * wide
    for x0, greasy, name in ((0.15, False, "on clean glass"), (7.0, True, "on greasy glass")):
        x1 = x0 + 6.3
        line = hills(x0, x1, 1.95, 0.27, seed=5, waves=5)
        mid = (x0 + x1) / 2
        if greasy:
            skin = [(a, b + 0.09) for a, b in line]
            area(c, line + skin[::-1], tint(FAT, 0.4), FAT, 0.6)
            top = max(b for a, b in skin if abs(a - mid) < 0.6)
            r = 1.12                                             # a circle cut off at its foot, with nearly the area of the flat drop
            foot = math.sqrt(r * r - (0.62 * r) ** 2)
            pts = [(mid + r * math.sin(t), top + 0.62 * r + r * math.cos(t)) for t in [math.radians(-128.3 + 256.6 * k / 60) for k in range(61)]]
            area(c, pts, GLUE, GLUE_EDGE, 1.0)
            part = r * r * math.radians(128.3) + foot * 0.62 * r
            assert 0.7 < part / size < 1.1
            words(c, mid + 1.45, top + 0.75, ["air is left", "in the valleys"], pos="right")
        else:
            under = [(a, b) for a, b in line if abs(a - mid) <= wide]
            cap = [(mid + wide * math.cos(t), max(1.95, 1.95 + flat * (1 - math.cos(t) ** 2))) for t in [math.pi * k / 60 for k in range(61)]]
            area(c, under + cap, GLUE, GLUE_EDGE, 1.0)
            words(c, mid, 3.75, "it reaches the ground")
        ground(c, line, 1.1)
        words(c, mid, 0.5, name)
