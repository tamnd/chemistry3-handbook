"""S14, Chapter 11, fig:gia-two-nets. A piece of diamond and a piece of graphite at the same scale."""

from _s14_11 import BOND, FLAT, GAP, STRUT, View, diamond, near, page, paint, sheet

from chb.figlib import FULL, figure


@figure("s14-11-two-nets-one-element", size=(FULL, 2.55), kind="crystal",
        alt="Left: a block of diamond, a net in which each atom has four neighbours in all directions, with no free gap. "
            "Right: a piece of graphite at the same scale, three flat layers with wide gaps between them.")
def two_nets(c):
    page(c, FULL, 2.55)
    p = [tuple(x - 3.5668 for x in q) for q in diamond(2)]
    p = [q for q in p if abs(q[0]) + abs(q[1]) + abs(q[2]) < 7.0]
    b = near(p, BOND)
    v = View(3.1, 3.55, 0.6, az=20, el=13)
    keep = {i for x in b for i in x if sum(i in y for y in b) > 1}
    order = {old: new for new, old in enumerate(sorted(keep))}
    paint(c, v, [p[i] for i in sorted(keep)], [(order[i], order[j]) for i, j in b if i in keep and j in keep], r=0.13)
    w = View(9.9, 3.55, 0.6, az=8, el=9)
    for k in (-1, 0, 1):
        pts, links = sheet(4, 3, z=k * GAP, shift=(0, FLAT if k == 0 else 0))
        paint(c, w, pts, links, r=0.13, depth=(-6.5, 5.5))
    c.text((3.1, 0.35), STRUT + "diamond")
    c.text((9.9, 0.35), STRUT + "graphite")
