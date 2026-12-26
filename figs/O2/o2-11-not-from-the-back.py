"""O2, Chapter 11, fig:dzn-not-from-the-back. A chain with chlorine has a free back; on a ring the back of the bond is the inside of the ring."""

from _o2 import cross, hook, page
from _o2_11 import GREY, IN, OUT, Ring, at_angle, block, bond, group, heading, say

from chb.figlib import FULL, figure

H = 2.45


@figure("o2-11-not-from-the-back", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Left: a carbon atom of a chain with chlorine on its right side. A blue arrow comes from Nu on the left, where the back is free, and grey dashed bonds show how the three other bonds fold over to the right. "
            "Right: a ring with chlorine at its upper corner. The arrow from Nu starts inside the ring, and a cross says that this way is closed.")
def back(c):
    page(c, FULL, H)
    heading(c, 3.3, 5.85, "on a chain")
    heading(c, 10.1, 5.85, "on a ring")
    c.segment((6.75, 0.3), (6.75, 6.0), color="light", width=0.8)
    p = (3.3, 3.35)
    bond(c, p, (4.7, 3.35), first=0.2, last=0.25, colour=OUT, width=1.4)
    group(c, (4.8, 3.35), "Cl", colour=OUT)
    for a, letters, side in ((110, "H3C", "left"), (205, "H", "left"), (-110, "H", "right")):
        bond(c, p, p + 1.05 * at_angle(a), first=0.2, last=0.2)
        c.segment(p + 0.25 * at_angle(180 - a), p + 0.85 * at_angle(180 - a), color=GREY, width=0.9, dash="dashed")
        group(c, p + 1.05 * at_angle(a), "CH3" if side == "left" and letters != "H" else letters, side)
    group(c, p, "C")
    block(c, (0.95, 3.35), (2.0, 3.35), 0.13, IN)
    group(c, (0.55, 3.35), "Nu", colour=IN)
    hook(c, 0.6, 1.05)
    say(c, 0.95, 1.05, "the back is free, and", pos="right")
    say(c, 0.95, 0.6, "the three bonds fold over", pos="right")
    r = Ring(c, 10.1, 2.85, 1.2, width=1.1)
    bond(c, r[1], r.out(1, 0.85), first=0, last=0.25, colour=OUT, width=1.4)
    group(c, r.out(1, 0.85) + (0.05, 0), "Cl", colour=OUT)
    group(c, (10.1, 2.5), "Nu", colour=IN)
    block(c, (10.1, 2.8), (10.1, 3.7), 0.13, IN)
    cross(c, 10.1, 3.2, 0.2)
    say(c, 10.1, 1.05, "the back is the inside of the ring:")
    say(c, 10.1, 0.6, "no room, and no bond can fold over")
