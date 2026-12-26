"""T1, Chapter 6, Section 3. Three pots of boiling water under three pressures."""

import math

from _t1 import page
from _t1_06 import GREY, METAL, PALE, WATER, flame, p_star, rect, thermometer, tint, wisps, words

from chb.figlib import FULL, figure

H = 3.2
POTS = (("on a mountain", 70, 90, False), ("at the sea", 101, 100, False), ("closed, with a valve", 199, 120, True))


@figure("t1-06-three-pots", size=(FULL, H), kind="drawing",
        alt="Three pots of boiling water over flames, each with a thermometer. On a mountain, under 70 kilopascals, the water has 90 degrees Celsius. At the sea, under 101 kilopascals, it has 100 degrees. In a closed pot with a valve, under 199 kilopascals, it has 120 degrees.")
def way(c):
    page(c, FULL, H)
    for k, (name, p, t, closed) in enumerate(POTS):
        assert abs(p_star(t) / p - 1) < 0.006
        x = 1.0 + 4.35 * k
        y, w, h = 2.4, 2.7, 2.1
        flame(c, x + 0.9, y - 0.62, 0.42)
        flame(c, x + 1.8, y - 0.62, 0.42)
        c.path([(x + 0.08, y + 0.08), (x + w - 0.08, y + 0.08), (x + w - 0.08, y + 1.35), (x + 0.08, y + 1.35)], closed=True, color=None, fill=PALE)
        c.segment((x + 0.08, y + 1.35), (x + w - 0.08, y + 1.35), color=WATER, width=1.0)
        for i, r in enumerate((0.1, 0.07, 0.12, 0.08, 0.1, 0.07, 0.09)):
            c.circle((x + 0.35 + 0.23 * i, y + 0.3 + 0.27 * ((2 * i) % 4)), r, color=WATER, width=0.8, fill="white")
        c.path([(x, y + h), (x, y), (x + w, y), (x + w, y + h)], width=1.8, color=METAL)
        for side in (x - 0.35, x + w):
            rect(c, side, y + 1.55, side + 0.35, y + 1.75, colour=METAL, fill=tint(METAL, 0.2))
        if closed:
            n = 24
            top = [(x + w / 2 - (w / 2 + 0.1) * math.cos(math.pi * i / n), y + h + 0.42 * math.sin(math.pi * i / n)) for i in range(n + 1)]
            c.path(top, closed=True, width=1.8, color=METAL, fill=tint(METAL, 0.6))
            rect(c, x + 0.62, y + h + 0.38, x + 0.92, y + h + 0.75, colour=GREY, fill=tint(GREY, 0.4))
            wisps(c, x + 0.77, y + h + 0.85, 0.5, 1)
        else:
            wisps(c, x + 0.8, y + h + 0.1, 0.75)
        thermometer(c, x + 2.1, y + 0.45, 3.0, (t - 40) / 110)
        words(c, x + w / 2, 7.55, name)
        words(c, x + w / 2, 7.05, f"{p} kPa", colour="mutedtext")
        words(c, x + w / 2, 1.2, f"boils at {t} °C")
    words(c, 6.73, 0.45, "The heat goes into steam, and the temperature stays.", colour="mutedtext")
