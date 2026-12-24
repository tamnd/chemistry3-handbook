"""O2, Chapter 11, fig:dzn-check-exit. One ion in the middle and four products for the check question."""

from _o2 import page
from _o2_11 import CENTRE, GREY, Ring, arrow, bond, bridge, group, line, panel, plus, tag, tint

from chb.figlib import FULL, figure

H = 3.0
B = 0.5


@figure("o2-11-check-which-exit", size=(FULL, H), aspect="auto", kind="structure",
        alt="In the middle an ion: a ring with CH3 and, opposite, N2 with a plus. Four arrows lead to four products. A: the ring with CH3 and OH. B: with CH3 and Br. C: with CH3 only. D: two rings with N=N between them, CH3 at one end and OH at the other.")
def exits(c):
    page(c, FULL, H)
    panel(c, 4.55, 2.75, 8.95, 4.75, CENTRE, tint(CENTRE, 0.94), 1.0)
    r = Ring(c, 6.35, 3.75, B, turn=-90)
    r.guest(4, "CH3")
    n, m = r.out(1), r.out(1, 2.3)
    bond(c, r[1], n, first=0)
    bond(c, n, m, 3)
    group(c, n, "N")
    group(c, m, "N")
    plus(c, n + (0.0, 0.3))
    for letter, x, y, guest in (("A", 2.0, 6.3, "OH"), ("B", 11.0, 6.3, "Br"), ("C", 2.0, 1.2, "")):
        q = Ring(c, x, y, B, turn=-90)
        q.guest(4, "CH3")
        if guest:
            q.guest(1, guest)
        tag(c, letter, x - 1.5, y + 0.65)
    a, z, *_ = bridge(c, 9.55, 0.95, B)
    line(c, a[5], a.out(5, 0.68))
    group(c, a.out(5), "CH3", "left")
    line(c, z[2], z.out(2, 0.68))
    group(c, z.out(2), "OH")
    tag(c, "D", 8.55, 1.85)
    for p, q in (((5.2, 4.85), (3.5, 5.85)), ((8.3, 4.85), (9.5, 5.85)), ((5.2, 2.65), (3.5, 1.65)), ((8.2, 2.65), (9.0, 2.0))):
        arrow(c, p, q, colour=GREY, width=1.0)
