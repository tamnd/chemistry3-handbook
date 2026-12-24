"""P7, Chapter 9, fig:way-flat-and-round. The way to a wide plate and the way to a tiny disc."""

import math

from _p7 import GREY, STRUT, page, tint
from _p7_09 import PARTNER, metal, water

from chb.figlib import FULL, figure


@figure("p7-09-flat-and-round", size=(FULL, 2.8), kind="drawing",
        alt="Two pictures of liquid above a floor. Left: the whole floor is metal, and parallel arrows come straight down; dashed lines are level. Right: only a tiny piece of the floor is metal; arrows come to it "
            "from all directions of a half circle, and the dashed lines are half circles.")
def both(c):
    page(c, FULL, 2.8)
    base, top = 1.7, 6.3
    for x0 in (0.4, 7.0):
        water(c, x0, base, x0 + 6.0, top)
    metal(c, 0.4, base - 0.4, 6.4, base)
    for y in (base + 1.0, base + 2.0, base + 3.0):
        c.segment((0.5, y), (6.3, y), color=GREY, width=0.9, dash="dashed")
    for k in range(6):
        c.arrow((0.9 + k, top - 0.35), (0.9 + k, base + 0.15), color=PARTNER, width=1.5)
    c.path([(7.0, base - 0.4), (13.0, base - 0.4), (13.0, base), (7.0, base)], closed=True, color="ink", width=0.7, fill=tint(GREY, 0.88))
    m = 10.0
    metal(c, m - 0.22, base - 0.4, m + 0.22, base)
    for r in (1.0, 2.0, 2.9):
        c.path([(m + r * math.cos(math.pi * k / 40), base + r * math.sin(math.pi * k / 40)) for k in range(41)], color=GREY, width=0.9, dash="dashed")
    for deg in (12, 38, 64, 90, 116, 142, 168):
        a = math.radians(deg)
        far = min(2.85 / max(abs(math.cos(a)), 1e-9), 4.3)
        far = min(far, 3.9)
        if deg in (38, 142):
            far = 3.5
        c.arrow((m + far * math.cos(a), base + far * math.sin(a)), (m + 0.42 * math.cos(a), base + 0.42 * math.sin(a)), color=PARTNER, width=1.5)
    c.text((3.4, 0.75), STRUT + "wide plate: from one direction")
    c.text((10.0, 0.75), STRUT + "tiny disc: from all sides")
    c.text((7.15, base - 0.2), STRUT + "does not conduct", pos="right", gap=0, size="footnotesize")
