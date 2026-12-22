"""F1, Chapter 8, fig:vec-two-planes. Hydrogen peroxide as an open book: each page holds three of the four atoms."""

import numpy as np
from _f1_08 import CHAIN, FIRST, SECOND, Stage, twist

from chb.figlib import WIDE, figure, tint

assert round(twist(CHAIN), 1) == 113.7


@figure("f1-08-two-planes", size=(WIDE, 2.7), kind="molecule-3d",
        alt="Two planes that meet in the bond between the two oxygen atoms, like the pages of an open book. One plane holds the first "
            "hydrogen and both oxygens, the other one holds both oxygens and the second hydrogen. The angle between the planes is 113.7 degrees.")
def two_planes(c):
    s = Stage(c, turn=-70, tilt=33, scale=1.75)
    ha, oa, ob, hb = CHAIN
    out = np.array([0.55, 0, 0])
    front = np.array([1.15, 0, 0])
    for h, colour, lift in ((ha, FIRST, 0), (hb, SECOND, 0)):
        up = np.array([0, h[1], h[2]]) * 1.45
        s.face([oa + front, oa + front + up, ob - out + up, ob - out], fill=tint(colour, 0.8), color=colour, width=0.8, lift=lift - 9)
    s.line(oa + front, ob - out, color="muted", width=0.8)
    for p, q in ((ha, oa), (oa, ob), (ob, hb)):
        s.line(p, q, color="ink", width=2.6, lift=0.3)
    for p, sym, name, r in ((ha, "H", "A", 0.26), (oa, "O", "B", 0.34), (ob, "O", "C", 0.34), (hb, "H", "D", 0.26)):
        s.ball(p, sym, r, lift=0.6)
    s.show()
    for p, name, side, gap in ((ha, "A", "below right", 8), (oa, "B", "above right", 11), (ob, "C", "left", 14), (hb, "D", "right", 11)):
        c.text(s.at(p), name, pos=side, gap=gap, color="ink")
    u, v = (np.array([0, h[1], h[2]]) / np.hypot(h[1], h[2]) for h in (ha, hb))
    edge = oa + front
    c.angle(s.at(edge), s.at(edge + v), s.at(edge + u), None, r=22)
    c.text(s.at(edge), "113.7°", pos="below", gap=4)
