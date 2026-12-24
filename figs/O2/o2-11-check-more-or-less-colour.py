"""O2, Chapter 11, fig:dzn-check-colour. Four molecules: which row is long, and what sits at its ends?"""

from _o2 import page
from _o2_11 import Ring, at_angle, bridge, line, nitro, tag

from chb.figlib import FULL, figure

H = 2.75
B = 0.52


@figure("o2-11-check-more-or-less-colour", size=(FULL, H), aspect="auto", kind="structure",
        alt="Four molecules. A: a ring with a nitro group. B: two rings with N=N between them. C: the same with N(CH3)2 at one end and a nitro group at the other. D: two rings joined by a chain of two carbon atoms with single bonds.")
def four(c):
    page(c, FULL, H)
    tag(c, "A", 0.4, 6.4)
    a = Ring(c, 2.4, 5.2, B, turn=-90)
    nitro(c, a, 1)
    tag(c, "B", 7.0, 6.4)
    bridge(c, 8.9, 4.85, B)
    tag(c, "C", 0.4, 3.0)
    r, s, *_ = bridge(c, 2.5, 1.45, B)
    r.guest(5, "N(CH3)2", side="left")
    nitro(c, s, 2)
    tag(c, "D", 7.0, 3.0)
    r = Ring(c, 8.9, 1.2, B)
    p = r.out(2)
    q = p + B * at_angle(-30)
    z = q + B * at_angle(30)
    s = Ring(c, *(z + B * at_angle(30)), B)
    line(c, r[2], p, q, s[5])
