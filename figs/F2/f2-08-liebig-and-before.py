"""F2, Chapter 8, fig:dis-liebig-and-before. The condenser of Weigel, drawn from the words of 1771: two tubes of tinned iron, two feet long, with a gap of a third to a half of a finger."""

import math

from _f2_08 import PUSH, STEEL, WATER, note, tint

from chb.figlib import FULL, figure
from chb.figlib import chem as ch

LONG, GAP, IN = 24.0, 0.9, 0.9        # drawn shorter than two feet


@figure("f2-08-liebig-and-before", size=(FULL, 2.3), kind="story",
        alt="A long thin tube slopes down to the right inside a wider one. The wide tube is closed at its low end. A pipe with a funnel brings water into its low end from above. The water fills the "
            "wide tube and runs out at its open high end. Vapour comes in at the high end of the thin tube, and drops leave at its low end.")
def weigel(c):
    a = math.radians(12)
    d, n = (math.cos(a), -math.sin(a)), (math.sin(a), math.cos(a))

    def at(u, v):
        return (u * d[0] + v * n[0], u * d[1] + v * n[1])
    c.view(-8.0, 31.0, -9.5, 7.8)
    out = IN + GAP
    c.path([at(0, -out), at(LONG, -out), at(LONG, out), at(0, out)], closed=True, color=None, fill=tint(WATER, 0.72))
    c.path([at(0, out), at(LONG, out), at(LONG, -out), at(0, -out)], width=1.4, color=STEEL)
    c.path(ch.glass.tube(at(-4.0, 0), at(LONG + 3.0, 0), IN), closed=True, fill="white", color=None)
    for s in (-1, 1):
        c.path([at(-4.0, s * IN), at(LONG + 3.0, s * IN)], width=1.2, color=STEEL)
    foot = at(LONG - 1.6, out)
    top = 4.6
    c.path([(foot[0] - 0.45, foot[1] - 0.1), (foot[0] + 0.45, foot[1] - 0.1), (foot[0] + 0.45, top), (foot[0] + 1.6, top + 1.8), (foot[0] - 1.6, top + 1.8), (foot[0] - 0.45, top)], closed=True,
           color=None, fill=tint(WATER, 0.72))
    for s in (-1, 1):
        c.path([(foot[0] + s * 0.45, foot[1]), (foot[0] + s * 0.45, top), (foot[0] + s * 1.9, top + 2.3)], width=1.3, color=STEEL)
    c.arrow((foot[0], 3.4), (foot[0], 0.2), color=WATER, width=1.2)
    low = at(0, -out)
    c.path([low, (low[0] - 0.35, low[1] - 1.0), (low[0] - 0.4, low[1] - 3.4)], color=WATER, width=2.4, arrow="->")
    c.arrow(at(-3.6, 0), at(-0.4, 0), color=PUSH, width=1.2)
    end = at(LONG + 3.0, 0)
    for k in (1.6, 3.0):
        c.circle((end[0], end[1] - k), 0.26, fill=WATER, color=WATER, width=0.4)
    c.text(at(-4.2, 0), "vapour", pos="left", color=PUSH)
    c.text((foot[0] + 2.1, top + 1.2), "cold water", pos="right", color=WATER)
    c.text((low[0] + 0.3, low[1] - 3.6), "warm water runs over", pos="right", color=WATER)
    note(c, (12.0, 3.4), "tinned iron", at(11.4, out + 0.05), pos="above")
