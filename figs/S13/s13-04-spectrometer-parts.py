"""S13, Chapter 4, fig:iso-spectrometer-parts. The five steps of a mass spectrometer."""

import math

from _s13 import page
from _s13_04 import HEAVY, LIGHT

from chb.figlib import FILL, FULL, figure, tint

X, Y = 7.2, 4.35                    # where the ions enter the magnet
R1 = 2.35
R2 = R1 * math.sqrt(22 / 20)
assert f"{R2 / R1:.3f}" == "1.049"


@figure("s13-04-spectrometer-parts", size=(FULL, 2.7), kind="apparatus",
        alt="A mass spectrometer from left to right. One: a little neon gas comes in. Two: electrons knock one electron out of an atom, and an ion is "
            "left. Three: two plates pull the ions and make them fast. Four: a magnet bends their way, and the lighter ions bend more. "
            "Five: a counter counts the ions that arrive in each place.")
def parts(c):
    page(c, FULL, 2.7)
    c.path([(X, Y - R2), (X + 3.35, Y - R2), (X + 3.35, 5.15), (X, 5.15)], closed=True, color=None, fill=tint("#6B7280", 0.82), layer=FILL)
    c.text((X + 2.1, 4.75), "4 a magnet bends", pos="center")
    c.rounded_rect(0.5, 3.6, 2.7, 5.1, 0.25, color="ink", width=1.0, fill=tint(LIGHT, 0.9))
    c.arrow((1.0, 6.1), (1.0, 5.2), color="ink", width=1.0)
    c.text((1.2, 5.75), "1 neon gas", pos="right", gap=0)
    for x, y in ((1.0, 4.0), (1.5, 4.7), (2.2, 4.75), (0.9, 4.65)):
        c.circle((x, y), 0.12, color=LIGHT, width=0.7, fill=tint(LIGHT, 0.6))
    c.circle((2.0, Y), 0.13, color=HEAVY, width=0.7, fill=tint(HEAVY, 0.4))
    c.text((0.5, 3.15), "2 make ions", pos="right", gap=0)
    for x, sign, ink in ((3.6, "+", "#BE123C"), (5.6, "-", "#1D4ED8")):
        for a, b in ((3.5, Y - 0.18), (Y + 0.18, 5.2)):
            c.segment((x, a), (x, b), color=ink, width=2.6)
        c.label((x, 5.45), sign, pos="center", color=ink)
    c.text((4.6, 3.05), "3 pull them fast", pos="center")
    c.arrow((2.3, Y), (X, Y), color="ink", width=1.4)
    for r, ink in ((R1, LIGHT), (R2, HEAVY)):
        n = 40
        t = [math.pi / 2 * k / n for k in range(n + 1)]
        c.path([(X + r * math.sin(a), Y - r * (1 - math.cos(a))) for a in t], color=ink, width=1.6)
        c.arrow((X + r, Y - r), (X + r, 1.0), color=ink, width=1.6)
    c.path([(X + 1.6, 0.35), (X + 3.1, 0.35), (X + 3.1, 0.75), (X + 1.6, 0.75)], closed=True, color="ink", width=1.0, fill="white")
    c.text((X + 1.5, 0.35), "5 count them", pos="left", gap=2)
    c.text((X + 3.55, 2.7), "lighter ions", pos="right", gap=0, color=LIGHT)
    c.text((X + 3.55, 2.25), "bend more", pos="right", gap=0, color=LIGHT)
