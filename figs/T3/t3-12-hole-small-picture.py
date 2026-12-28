"""T3, Chapter 12, fig:gwr-hole-small-picture. The Earth from the side and from below, with a round cap of 26.6 million square kilometres at the South Pole. The cap reaches to 63.6 degrees south."""

import math

from _t3 import ROUND, WATER, page, tint, words

from chb.figlib import FULL, figure

R = 6371.0
AREA = 26.6e6
THETA = math.acos(1 - AREA / (2 * math.pi * R * R))
assert round(90 - math.degrees(THETA), 1) == 63.6 and round(100 * AREA / (4 * math.pi * R * R), 1) == 5.2


@figure("t3-12-hole-small-picture", size=(FULL, 2.8), kind="map",
        alt="Two views of the Earth as a ball. From the side a cap at the bottom reaches up to 63.6 degrees south. From below the "
            "same cap is a round spot in the middle of the disc. Its area is 26.6 million square kilometres, about 5 percent of the "
            "surface.")
def views(c):
    page(c, FULL, 2.8)
    r = 2.25
    for x, name in ((3.0, "from the side"), (10.4, "from below")):
        c.circle((x, 3.45), r, fill=tint(WATER, 0.9), color=WATER, width=1.2)
        words(c, x, 6.35, name)
    x, y = 3.0, 3.45
    for lat in (60, 30, 0, -30, -60):
        a = math.radians(lat)
        c.segment((x - r * math.cos(a), y + r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), color=WATER, width=1.1 if lat == 0 else 0.5)
    ends = [(x + r * math.sin(t), y - r * math.cos(t)) for t in (THETA * (2 * i / 40 - 1) for i in range(41))]
    c.polygon(ends, fill=tint(ROUND, 0.45), color=ROUND, width=1.2)
    c.text((x + r + 0.12, y), "\\strut equator", pos="right", color=WATER, gap=0)
    c.text((x + r * math.sin(THETA) + 0.75, y - r * math.cos(THETA) - 0.15), "\\strut 63.6$^\\circ$ south", pos="right", color=ROUND, gap=0)
    c.segment((x + r * math.sin(THETA) + 0.7, y - r * math.cos(THETA) - 0.15), ends[-1], color=ROUND, width=0.7)
    x = 10.4
    for lat in (30, 60):
        c.circle((x, y), r * math.cos(math.radians(lat)), color=WATER, width=0.5)
    c.circle((x, y), r * math.sin(THETA), fill=tint(ROUND, 0.45), color=ROUND, width=1.2)
    c.circle((x, y), 0.05, fill="ink", color="ink")
    words(c, 6.73, 0.6, "the cap: 26.6 million km$^2$, about 5 percent of the surface of the Earth", colour=ROUND)
