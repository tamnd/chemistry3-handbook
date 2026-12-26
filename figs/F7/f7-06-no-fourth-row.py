"""F7, Chapter 6, fig:chr-no-fourth. Three sticks in the corner of a room, and a fourth one that stands at a slant."""

from _f7 import WRONG, page
from _f7_06 import DARK, MIRROR, TURN, cross, tint

from chb.figlib import WIDE, figure


@figure("f7-06-no-fourth-row", size=(WIDE, 2.5), kind="drawing",
        alt="The corner of a room with a floor and two walls. Three sticks lie in the three edges, each at a right angle to the two others. A fourth stick with a question mark leans into the room, and a red cross stands beside it.")
def corner(c):
    page(c, WIDE, 2.5)
    o, a, b, up = (4.0, 3.0), (1.0, 1.45), (8.6, 2.0), (4.0, 6.15)
    c.path([o, a, (a[0], a[1] + 3.15), up], closed=True, color=None, fill=tint(DARK, 0.8))
    c.path([o, b, (b[0], b[1] + 3.15), up], closed=True, color=None, fill=tint(DARK, 0.88))
    c.path([o, a, (a[0] + b[0] - o[0], a[1] + b[1] - o[1]), b], closed=True, color=None, fill=tint(DARK, 0.7))
    for p, color in ((a, TURN), (b, TURN), (up, TURN)):
        c.segment(o, (o[0] + 0.93 * (p[0] - o[0]), o[1] + 0.93 * (p[1] - o[1])), color=color, width=4.0)
    c.segment(o, (6.6, 4.9), color=MIRROR, width=3.4, dash="dashed")
    c.text((6.95, 5.1), "?", size="large")
    cross(c, (7.6, 5.1), 0.2)
    assert WRONG
