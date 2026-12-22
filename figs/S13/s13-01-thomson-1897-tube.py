"""S13, Chapter 1, fig:ray-tube-1897. The tube of thomson1897 (its fig. 2) with the names of its parts: cathode C, slits A and
B, plates D and E, scale at the round end."""

import math

from _s13_01 import (
    ELECTRON,
    FULL,
    GLOW,
    IRON,
    bend,
    cathode,
    figure,
    page,
    plate,
    tint,
    tube,
)


@figure("s13-01-thomson-1897-tube", size=(FULL, 1.95), kind="apparatus",
        alt="A long glass tube. From left to right: the cathode C, two metal blocks A and B with narrow slits, two long plates D and E "
            "one above the other, and a round end with a scale on it. A blue ray goes through the slits, bends up between the plates "
            "and makes a green spot on the scale.")
def tube97(c):
    page(c, FULL, 1.95)
    y = 2.5
    end = tube(c, 0.9, y, long=11.6, neck=0.72, belly=1.65, glow=False)
    cathode(c, 1.6, y, h=0.6)
    for x, name in ((2.9, "A"), (4.3, "B")):
        for s in (1, -1):
            c.path([(x, y + 0.05 * s), (x + 0.3, y + 0.05 * s), (x + 0.3, y + 0.68 * s), (x, y + 0.68 * s)], closed=True, color="ink", width=0.6,
                   fill=tint(IRON, 0.4))
        c.text((x + 0.15, y - 0.72), name, pos="below", gap=3)
    c.text((1.65, y - 0.72), "C", pos="below", gap=3)
    x0, x1 = 5.6, 8.0
    plate(c, x0, x1, y + 0.4, 0.16, 1, 5)
    plate(c, x0, x1, y - 0.56, 0.16, -1, 5)
    c.text((6.8, y + 0.72), "D", pos="above", gap=3)
    c.text((6.8, y - 0.72), "E", pos="below", gap=3)
    c.segment((1.72, y), (x0, y), color=ELECTRON, width=1.4)
    pts = bend(x0, x1, y, 0.17, end - 0.16)
    c.path(pts, color=ELECTRON, width=1.4)
    mid, r = end - 1.65, 1.65
    for a in range(-40, 41, 8):
        q = math.radians(a)
        c.segment((mid + r * math.cos(q), y + r * math.sin(q)), (mid + (r + 0.13) * math.cos(q), y + (r + 0.13) * math.sin(q)), color="ink", width=0.7)
    c.circle(pts[-1], 0.13, color=GLOW, fill=GLOW, width=0.4)
    c.text((end + 0.2, y), "scale", pos="right", gap=0)
    c.text((1.6, 0.55), "cathode", pos="center")
    c.text((3.75, 0.55), "slits", pos="center")
    c.text((6.8, 0.55), "plates", pos="center")
    c.text((mid, 0.55), "green spot", pos="center", color=GLOW)
