"""F2, Chapter 9, fig:tlc-clear-and-clear. One flask at ten and at eleven o'clock."""

import math

from _f2_09 import page, tint

from chb.figlib import WIDE, figure
from chb.figlib import chem as ch

CLEAR = "#9DB8C6"


def clock(c, at, r, hour):
    c.circle(at, r, fill="white", width=1.0)
    for i in range(12):
        a = math.radians(30 * i)
        c.segment((at[0] + 0.82 * r * math.sin(a), at[1] + 0.82 * r * math.cos(a)), (at[0] + 0.95 * r * math.sin(a), at[1] + 0.95 * r * math.cos(a)), width=0.6)
    for a, u, w in ((30 * hour, 0.5, 1.6), (0, 0.72, 1.0)):
        a = math.radians(a)
        c.segment(at, (at[0] + u * r * math.sin(a), at[1] + u * r * math.cos(a)), width=w)


@figure("f2-09-clear-and-clear", size=(WIDE, 1.9), kind="apparatus",
        alt="Two conical flasks side by side, each half full of a clear liquid, and above each a clock. The first clock says ten, the second eleven. The two flasks look the same.")
def clear_and_clear(c):
    c.view(0, 34, 0, 15.2)
    for x, hour in ((10.5, 10), (26.5, 11)):
        p = ch.glass.conical_flask(c, (x, 0.4), 250, 0)
        top = 3.6
        wall = [(r, z) for r, z in p.outline]
        cut = []
        for (r0, z0), (r1, z1) in zip(wall, wall[1:], strict=False):
            if z0 <= top:
                cut.append((r0, z0))
            if (z0 - top) * (z1 - top) < 0:
                t = (top - z0) / (z1 - z0)
                cut.append((r0 + t * (r1 - r0), top))
        c.path([(x + r, 0.4 + z) for r, z in cut] + [(x - r, 0.4 + z) for r, z in reversed(cut)], closed=True, color=None, fill=tint(CLEAR, 0.72))
        r = cut[-1][0]
        c.segment((x - r, 0.4 + top), (x + r, 0.4 + top), color=CLEAR, width=0.9)
        clock(c, (x - 7.0, 11.0), 2.3, hour)
        c.text((x - 7.0, 7.4), f"{hour} o'clock", gap=0)
