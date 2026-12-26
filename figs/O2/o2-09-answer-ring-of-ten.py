"""O2, Chapter 9, fig:bnz-answer-ten. The ring of ten with all angles at 120 degrees, to scale (C-C 140 pm, C-H 109 pm, room of a hydrogen atom 110 pm), and naphthalene."""

import numpy as np
from _o2_09 import BRICK, IN, WRONG, fused, page, way

from chb.figlib import FULL, figure, tint

H = 2.35
CC, CH, ROOM = 1.40, 1.09, 1.10                       # angstroms


@figure("o2-09-answer-ring-of-ten", size=(FULL, H), aspect="auto", kind="structure",
        alt="Left, the ring of ten drawn to scale with angles of 120 degrees. The hydrogen atom of the upper carbon atom in the middle and the one of the lower carbon atom would have to pass "
            "each other, and two large circles, the room that each of them needs, overlap almost completely. Right, naphthalene: the two carbon atoms have a bond instead.")
def ten(c):
    page(c, FULL, H)
    x, y, u = 3.3, 2.98, 0.98
    for s, colour in ((1, WRONG), (-1, IN)):
        h = y + s * u * (CC / 2 - CH)
        c.circle((x, h), u * ROOM, color=colour, width=1.0, fill=tint(colour, 0.75), layer=1, opacity=0.55)
    q = fused(c, x, y, ("1-2", "3-4", "4a-5", "6-7", "8-8a"), u * CC, 1.5, middle=False)
    for name, colour, d in (("8a", WRONG, 0.07), ("4a", IN, -0.07)):
        s = np.sign(y - q[name][1])
        e = q[name] + np.array([d, s * u * CH])
        c.path([q[name], e], color=colour, width=1.6)
        c.circle(e, 0.1, n=30, fill=colour, color=None)
    way(c, 6.35, y, 1.0)
    fused(c, 10.2, y, ("1-2", "3-4", "4a-8a", "5-6", "7-8"), u * CC, 1.5, fill=BRICK)
