"""E1, Chapter 10, fig:glu-net-from-two-tubes. Two kinds of small molecules become one net."""

from _e1_10 import CHAIN, GLUE_EDGE, arc, page, polar, tint, words

from chb.figlib import FULL, figure


def hook(c, p, angle):
    """An open hook at p that points in the direction `angle`."""
    c.path(arc(polar(p, angle, 0.13), 0.13, 0.13, angle + 55, angle + 305, 20), color=CHAIN, width=1.6)


def rod(c, p, q, a=True, b=True):
    c.segment(p, q, color=CHAIN, width=1.6)
    ang = 0 if p[1] == q[1] else 90
    if a:
        hook(c, p, ang + 180)
    if b:
        hook(c, q, ang)


def knot(c, p, r=0.24):
    """A molecule with four places, as a square with a round place on each side."""
    c.path([polar(p, 45 + 90 * k, 1.35 * r) for k in range(4)], closed=True, color=GLUE_EDGE, width=1.0, fill=tint(GLUE_EDGE, 0.6))
    for k in range(4):
        c.circle(polar(p, 90 * k, r + 0.06), 0.09, color=GLUE_EDGE, width=1.1, fill="white")


@figure("e1-10-net-from-two-tubes", size=(FULL, 2.45), kind="particles",
        alt="Left: from tube 1, four rods with an open hook at each end, and from tube 2, two squares with a round place on each side. Right, after an arrow: six squares in two rows of "
            "three, tied together by seven rods, and four more rods that hang on the net with one end. Four hooks are free at the outer ends.")
def net(c):
    page(c, FULL, 2.45)
    for p in ((0.6, 4.6), (2.2, 4.6), (0.6, 3.75), (2.2, 3.75)):
        rod(c, p, (p[0] + 0.7, p[1]))
    words(c, 1.75, 5.5, "tube 1: two hooks")
    knot(c, (1.0, 1.75))
    knot(c, (2.6, 1.75))
    words(c, 1.75, 2.7, "tube 2: four places")
    c.arrow((4.3, 3.2), (5.5, 3.2), color="ink", width=1.6)
    xs, ys = (7.6, 9.6, 11.6), (2.2, 4.2)
    e = 0.3
    for y in ys:
        for a, b in zip(xs, xs[1:]):
            c.segment((a + e, y), (b - e, y), color=CHAIN, width=1.6)
    for x in xs:
        c.segment((x, ys[0] + e), (x, ys[1] - e), color=CHAIN, width=1.6)
    for x, y, d in ((7.6, 4.2, -1), (11.6, 2.2, 1)):
        rod(c, (x + d * e, y), (x + d * (e + 0.7), y), a=False, b=False)
        hook(c, (x + d * (e + 0.7), y), 0 if d > 0 else 180)
    for x, y, d in ((9.6, 4.2, 1), (7.6, 2.2, -1)):
        c.segment((x, y + d * e), (x, y + d * (e + 0.6)), color=CHAIN, width=1.6)
        hook(c, (x, y + d * (e + 0.6)), 90 * d)
    for x in xs:
        for y in ys:
            knot(c, (x, y))
    words(c, 9.6, 0.45, "one giant molecule")
