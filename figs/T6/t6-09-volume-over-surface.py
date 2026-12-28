"""T6, Chapter 9, section 4. A slab, a rod and a sphere with the same volume over surface."""

# names
import math

from _t6 import page, says, tint, words
from _t6_09 import CLAY

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-09-volume-over-surface", size=(FULL, H), kind="drawing",
        alt="Three bodies side by side, drawn at one scale, with the same volume over surface L. A slab whose half thickness is L, open at two sides. A long rod whose radius is 2 L. A sphere whose radius is 3 L.")
def way(c):
    page(c, FULL, H)
    u, y, solid = 0.52, 4.1, tint(CLAY, 0.55)
    c.path([(1.6 - u, y - 1.7), (1.6 + u, y - 1.7), (1.6 + u, y + 1.7), (1.6 - u, y + 1.7)], closed=True, fill=solid, color=CLAY, width=1.2)
    c.path([(1.6 + u, y - 1.7), (2.9 + u, y - 1.1), (2.9 + u, y + 2.3), (1.6 + u, y + 1.7)], closed=True, fill=tint(CLAY, 0.35), color=CLAY, width=1.2)
    c.path([(1.6 - u, y + 1.7), (1.6 + u, y + 1.7), (2.9 + u, y + 2.3), (2.9 - u, y + 2.3)], closed=True, fill=tint(CLAY, 0.7), color=CLAY, width=1.2)
    c.arrow((1.6, y), (1.6 + u, y), width=1.2)
    words(c, 1.45, y + 0.42, "$L$")
    r = 2 * u
    c.path([(6.0, y + r), (8.2, y + r)], color=CLAY, width=1.2)
    c.path([(6.0, y + r)] + [(8.2 + 0.35 * math.sin(a), y + r * math.cos(a)) for a in [math.pi * i / 30 for i in range(31)]] + [(6.0, y - r)], closed=True, fill=tint(CLAY, 0.35), color=CLAY, width=1.2)
    c.path([(6.0 + 0.35 * math.cos(a), y + r * math.sin(a)) for a in [2 * math.pi * i / 60 for i in range(60)]], closed=True, fill=solid, color=CLAY, width=1.2)
    c.arrow((6.0, y), (6.0, y + r), width=1.2)
    words(c, 5.4, y + 1.35, "$2L$")
    r = 3 * u
    c.circle((11.2, y), r, fill=solid, color=CLAY, width=1.2)
    c.path([(11.2 + r * math.cos(a), y + 0.3 * r * math.sin(a)) for a in [math.pi + math.pi * i / 40 for i in range(41)]], color=CLAY, width=0.9)
    c.arrow((11.2, y), (11.2 + r * 0.8, y + r * 0.6), width=1.2)
    words(c, 11.5, y + 0.85, "$3L$")
    for x, a, b in ((2.3, "slab", "half the thickness"), (6.9, "long rod", "half the radius"), (11.2, "sphere", "a third of the radius")):
        words(c, x, 1.75, a)
        words(c, x, 1.25, f"L = {b}", colour="mutedtext")
    says(c, 13.35, 0.45, "drawn at one scale, for the same L")
