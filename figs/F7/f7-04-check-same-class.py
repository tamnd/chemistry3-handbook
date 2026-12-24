"""F7, Chapter 4, fig:mtb-class-check. Four pairs of moves of benzene."""

from _f7 import MIRROR, TURN, around, mark, page
from _f7_01 import DARK, PAPER, polar

from chb.figlib import FULL, figure


@figure("f7-04-check-same-class", size=(FULL, 2.0), kind="drawing",
        alt="Four rings of six carbon atoms from above, named A to D. A: a blue arrow by 60 degrees and a blue arrow by 300 degrees, both round the middle. B: two broken orange lines, each through two opposite atoms. C: one broken orange line through two opposite atoms and one through the middles of two opposite sides. D: the sign for a half turn in the middle of the ring, and a blue axis that lies in the ring with the same sign at its end.")
def pairs(c):
    page(c, FULL, 2.0)
    for k, name in enumerate("ABCD"):
        at = (1.75 + 3.32 * k, 2.4)
        ring = [polar(1.0, 60 * j, at) for j in range(6)]
        c.path(ring, closed=True, color=DARK, fill=PAPER, width=1.3)
        for p in ring:
            c.circle(p, 0.1, color=None, fill=DARK)
        c.text((at[0] - 1.3, 4.6), name, tick=True)
        if name == "A":
            mark(c, at, 6, 0.13)
            around(c, at, 0.68, 0, 60, TURN, 1.4)
            around(c, at, 0.4, 0, 300, TURN, 1.4)
        elif name in "BC":
            for a in (0, 60 if name == "B" else 90):
                c.segment(polar(1.45, a, at), polar(1.45, a + 180, at), color=MIRROR, width=1.4, dash="dashed")
        else:
            c.segment(polar(1.35, 180, at), polar(0.3, 180, at), color=TURN, width=1.4)
            c.segment(polar(0.3, 0, at), polar(1.35, 0, at), color=TURN, width=1.4)
            mark(c, at, 2, 0.24)
            mark(c, polar(1.5, 0, at), 2, 0.2)
        if k:
            c.segment((at[0] - 1.66, 0.4), (at[0] - 1.66, 4.7), color="light", width=0.8)
