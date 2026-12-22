"""P2, Chapter 11, fig:ele-misconception-electrons-swim. Two drawings of one cell, and one of them cannot run."""

from _p2_11 import BLUE, COPPER, ELECTRON, ZINC, electron, glass, liquid, plate

from chb.figlib import BACK, FULL, figure, tint
from chb.figlib import elements as el

W, H, X2, TOP = 2.9, 2.2, 4.3, 4.5                                           # one beaker, the second one, the wire


def cell(c, x0, name):
    """Two beakers, two strips, a bridge and a wire, with nothing that moves."""
    for x, colour, k in ((x0, "#8895A1", 0.9), (x0 + X2, BLUE, 0.7)):
        liquid(c, x, 0, x + W, H, colour, k)
        glass(c, x, 0, x + W, H + 0.45)
    a, b, w = x0 + 2.0, x0 + X2 + 0.9, 0.55
    c.path([(a, 1.1), (a, 3.5), (b, 3.5), (b, 1.1), (b - w, 1.1), (b - w, 3.5 - w), (a + w, 3.5 - w), (a + w, 1.1)],
           closed=True, width=0.9, fill=tint("muted", 0.85), layer=BACK)
    plate(c, x0 + 0.4, 0.3, x0 + 0.8, 3.1, ZINC)
    plate(c, x0 + X2 + W - 0.8, 0.3, x0 + X2 + W - 0.4, 3.1, COPPER)
    l, r = x0 + 0.6, x0 + X2 + W - 0.6
    c.path([(l, 3.1), (l, TOP), (r, TOP), (r, 3.1)], width=1.0)
    for x in (1.3, 3.1, 4.9):
        electron(c, (x0 + x, TOP), 0.17)
        c.arrow((x0 + x + 0.25, TOP), (x0 + x + 0.85, TOP), color=ELECTRON, width=1.1)
    c.text((x0 + 0.1, TOP + 0.35), name)
    c.text((x0 + 0.6, -0.4), "zinc")
    c.text((r, -0.4), "copper")


@figure("p2-11-misconception-electrons-swim", size=(FULL, 2.6), kind="apparatus",
        alt="Two drawings of the same cell with a zinc strip, a copper strip, a salt bridge and a wire. In both, electrons "
            "go through the wire from zinc to copper. In drawing A they leave the copper strip, go on through the liquid and "
            "the bridge and come back to the zinc. In drawing B a zinc ion leaves the zinc strip, a copper ion lands on "
            "the copper strip, and in the bridge a plus ion moves to the right and a minus ion to the left.")
def swim(c):
    cell(c, 0, "A")
    for p, q in (((6.0, 0.6), (5.1, 0.6)), ((4.93, 1.3), (4.93, 2.3)), ((4.6, 3.22), (3.75, 3.22)),
                 ((3.4, 3.22), (2.6, 3.22)), ((2.27, 2.7), (2.27, 1.85)), ((2.0, 0.6), (1.1, 0.6))):
        electron(c, p, 0.17)
        d = ((q[0] - p[0]) * 0.3, (q[1] - p[1]) * 0.3)
        c.arrow((p[0] + d[0], p[1] + d[1]), q, color=ELECTRON, width=1.1)
    x0 = 9.6
    cell(c, x0, "B")
    el.atom(c, (x0 + 1.4, 0.65), "Zn", r=0.42, charge=2)
    c.arrow((x0 + 1.9, 0.65), (x0 + 2.5, 0.65), width=0.9)
    el.atom(c, (x0 + 5.3, 0.6), "Cu", r=0.42, charge=2)
    c.arrow((x0 + 5.78, 0.6), (x0 + 6.3, 0.6), width=0.9)
    c.circle((x0 + 2.75, 3.22), 0.2, width=0.6, fill="white")
    c.text((x0 + 2.75, 3.22), "$+$")
    c.arrow((x0 + 3.0, 3.22), (x0 + 3.45, 3.22), width=0.9)
    c.circle((x0 + 4.55, 3.22), 0.2, width=0.6, fill="white")
    c.text((x0 + 4.55, 3.22), "$-$")
    c.arrow((x0 + 4.3, 3.22), (x0 + 3.85, 3.22), width=0.9)
