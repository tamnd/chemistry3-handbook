"""T6, Chapter 9, problems. A bead and a ring with the same mass."""

# names
import math

from _t6 import page, says, tint, words
from _t6_09 import CLAY, bead, same

from chb.figlib import FULL, figure
# end

H = 2.35


@figure("t6-09-problem-a-ring", size=(FULL, H), kind="drawing",
        alt="Two bodies of the same mass. On the left a full bead, 4 millimetres wide. On the right a ring that stands: 4 millimetres wide, with a hole of 2 millimetres, 3.6 millimetres high.")
def way(c):
    page(c, FULL, H)
    s, y = 0.72, 3.55
    r = 2 * s
    h = 32 / 9
    same(h, 3.6, 1)
    bead(c, 3.5, y, r, spots=50)
    c.segment((3.5 - r, 1.65), (3.5 + r, 1.65), width=0.9)
    words(c, 3.5, 1.3, "4 mm")
    x, y0, e = 9.0, 2.5, 0.3
    arc = [math.pi + math.pi * i / 30 for i in range(31)]
    top = y0 + 0.85 * h * s
    c.path([(x + r * math.cos(a), top + e * r * math.sin(a)) for a in reversed(arc)] + [(x + r * math.cos(a), y0 + e * r * math.sin(a)) for a in arc], closed=True, fill=tint(CLAY, 0.4), color=CLAY, width=1.2)
    for q, f in ((r, 0.65), (s, 0.05)):
        c.path([(x + q * math.cos(2 * a), top + e * q * math.sin(2 * a)) for a in arc], closed=True, fill=tint(CLAY, f), color=CLAY, width=1.0)
    c.segment((x - r, 1.65), (x + r, 1.65), width=0.9)
    words(c, x, 1.3, "4 mm, the hole 2 mm")
    c.segment((x + r + 0.35, y0), (x + r + 0.35, top), width=0.9)
    words(c, x + r + 0.45, (y0 + top) / 2, "3.6 mm", pos="right")
    says(c, 13.35, 0.5, "invented, with the same mass")
