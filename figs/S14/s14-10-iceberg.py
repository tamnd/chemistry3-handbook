"""S14, Chapter 10, fig:ice-iceberg. The parts of a block of ice above and below the water, to scale."""

import math

from _s14 import MARK, page
from _s14_10 import RHO_0, RHO_ICE, RHO_SEA, WET, block

from chb.figlib import BACK, FULL, figure, tint

LAKE, SEA = 1 - RHO_ICE / RHO_0, 1 - RHO_ICE / RHO_SEA
assert round(100 * LAKE) == 8 and round(100 * SEA) == 11


@figure("s14-10-iceberg", size=(FULL, 2.7), kind="drawing",
        alt="Two square blocks of ice in water. In fresh water 8 parts of 100 look out, in the sea 11 parts of 100. The rest is below the surface.")
def two(c):
    page(c, FULL, 2.7)
    level, s = 5.1, 3.6
    for name, x0, share, words, salt in (("(a)", 0.35, LAKE, "fresh water", False), ("(b)", 6.95, SEA, "the sea", True)):
        c.text((x0, 6.5), name, pos="right", gap=0)
        x1 = x0 + 6.15
        top = [(x0 + (x1 - x0) * k / 60, level + (0.05 * math.sin(1.1 * k) if salt else 0)) for k in range(61)]
        c.path([*top, (x1, 0.85), (x0, 0.85)], closed=True, fill=tint(WET, 0.78 if salt else 0.87), color=None, layer=BACK)
        c.path(top, color=WET, width=1.0)
        x, foot = x0 + 2.15, level - (1 - share) * s
        block(c, x, foot + s / 2, s, r=0.1, shine=False)
        c.segment((x - s / 2, level), (x + s / 2, level), color=WET, width=1.0, dash="dashed")
        u = x + s / 2 + 0.3
        c.segment((u - 0.12, level + share * s), (u + 0.12, level + share * s), width=0.9)
        c.segment((u, level + share * s), (u, foot), width=0.9)
        c.segment((u - 0.12, level), (u + 0.12, level), width=0.9)
        c.segment((u - 0.12, foot), (u + 0.12, foot), width=0.9)
        c.text((u + 0.25, level + share * s / 2 + 0.05), f"{100 * share:.0f} of 100", pos="right", gap=0, size="small", color=MARK, halo=True)
        c.text((u + 0.25, (level + foot) / 2), f"{100 - 100 * share:.0f} of 100", pos="right", gap=0, size="small")
        c.text(((x0 + x1) / 2, 0.42), words, size="small")
