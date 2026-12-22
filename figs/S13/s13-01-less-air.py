"""S13, Chapter 1, fig:ray-less-air. One tube with less and less air: ribbons of light, a glow, stripes, and glass that glows.
The order is that of ucsbglow2026 and thomson1906; colours and shapes are a sketch."""

import math

from _s13_01 import GLOW, WIDE, anode, cathode, figure, page, tint, tube

LIGHT = "#C2417C"
ROWS = (("much air", "no light"), ("less", "thin ribbons of light"), ("less again", "the air glows, with stripes"), ("almost none", "the glass glows"))


@figure("s13-01-less-air", size=(WIDE, 2.9), kind="apparatus",
        alt="Four equal tubes, one under the other. With much air there is no light. With less air a thin ribbon of light goes from "
            "plate to plate. With less again the space between the plates glows, with stripes. With almost no air the inside is dark "
            "and the glass at the right end glows green.")
def less(c):
    page(c, WIDE, 2.9)
    for k, (air, words) in enumerate(ROWS):
        y = 6.75 - 1.78 * k
        tube(c, 2.6, y, long=4.7, neck=0.34, belly=0.62, glow=k == 3)
        cathode(c, 3.05, y, h=0.46, sign=False)
        anode(c, 5.6, y, h=0.5, sign=False)
        if k == 1:
            for s in (1, -1):
                c.curve([(3.17 + 2.42 * i / 24, y + s * 0.09 * math.sin(math.pi * i / 24) + 0.03 * math.sin(1.9 * i)) for i in range(25)], color=LIGHT, width=0.9)
        if k == 2:
            c.path([(3.25, y - 0.22), (5.5, y - 0.22), (5.5, y + 0.22), (3.25, y + 0.22)], closed=True, color=None, fill=tint(LIGHT, 0.8))
            for i in range(9):
                x = 3.5 + 0.23 * i
                c.curve([(x, y - 0.21), (x + 0.07, y), (x, y + 0.21)], color=LIGHT, width=1.8)
        c.text((2.3, y), air, pos="left", gap=0)
        c.text((7.5, y), words.split(", ")[0] + ("," if ", " in words else ""), pos="right", gap=0, color=GLOW if k == 3 else "ink") if ", " not in words else None
        if ", " in words:
            a, b = words.split(", ")
            c.text((7.5, y + 0.2), a + ",", pos="right", gap=0)
            c.text((7.5, y - 0.22), b, pos="right", gap=0)
