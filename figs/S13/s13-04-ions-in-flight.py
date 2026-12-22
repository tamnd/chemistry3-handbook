"""S13, Chapter 4, fig:iso-ions-in-flight. Three ions of different mass in the same magnet, and one slit. The figure that moves has the
same sizes: interactive/ions-in-flight."""

import math

from _s13 import page
from _s13_04 import HEAVY, LIGHT, MIDDLE, atom

from chb.figlib import FILL, FULL, figure, tint

SLIT = 20
R = 4.0                                         # the radius for the mass of the slit, in cm of the drawing
assert [f"{R * math.sqrt(m / SLIT) * 2.5:.1f}" for m in (12, 20, 28)] == ["7.7", "10.0", "11.8"]


@figure("s13-04-ions-in-flight", size=(FULL, 2.55), kind="drawing",
        alt="Three ions with the masses 12, 20 and 28 u enter a magnet at the same point and in the same direction. The lightest one flies in the "
            "smallest circle and the heaviest one in the largest. After a quarter of a turn they meet a wall with one slit. The ion of 20 u goes through, "
            "and the other two hit the wall.")
def flight(c):
    page(c, FULL, 2.55)
    x0, y0 = 3.4, 5.5
    floor = y0 - R
    c.path([(x0, floor), (x0 + 6.0, floor), (x0 + 6.0, 6.05), (x0, 6.05)], closed=True, color=None, fill=tint("#6B7280", 0.86), layer=FILL)
    c.arrow((1.0, y0), (x0, y0), color="ink", width=1.4)
    c.text((1.0, 5.0), "ions come in", pos="right", gap=0)
    c.text((x0 + 5.0, 5.7), "the magnet", pos="center", color="mutedtext")
    for m, ink, at in ((12, LIGHT, 34), (20, MIDDLE, 40), (28, HEAVY, 27)):
        r = R * math.sqrt(m / SLIT)
        end = math.acos(max(0.0, 1 - R / r)) if r > R else math.pi / 2
        pts = [(x0 + r * math.sin(end * k / 50), y0 - r * (1 - math.cos(end * k / 50))) for k in range(51)]
        if r < R:
            pts.append((x0 + r, floor))
        c.path(pts, color=ink, width=1.6)
        atom(c, *pts[at], 0.26, ink, m)
    s = x0 + R
    for a, b in ((x0, s - 0.16), (s + 0.16, x0 + 6.0)):
        c.segment((a, floor), (b, floor), color="ink", width=3.0)
    c.arrow((s, floor), (s, floor - 0.85), color=MIDDLE, width=1.6)
    c.text((s + 0.25, floor - 0.6), "only 20 u goes through the slit", pos="right", gap=0, color=MIDDLE)
