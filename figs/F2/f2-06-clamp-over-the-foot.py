"""F2, Chapter 6, fig:bat-clamp-over-the-foot. A stand from the side and from above: the load is over the foot, or beside it."""

from _f2_06 import HOT, cross, good, hung, rack

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("f2-06-clamp-over-the-foot", size=(FULL * 0.92, 2.9), panels=2, kind="drawing",
        alt="Two stands from the side with a flask in a clamp. On the left the flask is over the long part of the foot, and an arrow for its weight goes down to the foot. "
            "On the right the clamp points the other way, the arrow goes past the foot, and the stand tips over.")
def foot(a, b):
    for c, side in ((a, 1), (b, -1)):
        c.view(-9.5, 9.5, -2.4, 17)
        rack(c, -3.4 * side, 0, 15.4, holds=[(1.9 * side, 11.6)], foot=(-1.6, 9.0) if side == 1 else (-1.6, 5.4))
        x = 2.9 * side
        hung(c, (x, 4.0), 100, 45, neck=5.0)
        c.arrow((x, 3.7), (x, 0.15 if side == 1 else -2.0), color=HOT, width=1.8)
    good(a, (7.6, 14.6), 0.8)
    cross(b, (7.6, 14.6), 0.8)
    b.path([(-4.6, 16.4), (-6.6, 15.8), (-8.0, 14.4)], arrow="->", width=1.2, smooth=True)
    a.caption, b.caption = "weight over the foot", "weight beside it"
