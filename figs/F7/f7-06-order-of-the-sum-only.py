"""F7, Chapter 6, fig:chr-order-only. Six people in a circle change their places."""

import math

from _f7 import TURN, page
from _f7_06 import DARK, polar, tint

from chb.figlib import FULL, figure

COATS = ("#FCA5A5", "#FDBA74", "#FDE68A", "#A7F3D0", "#93C5FD", "#D8B4FE")


def person(c, at, colour, name):
    x, y = at
    c.path([(x - 0.34, y - 0.62), (x + 0.34, y - 0.62), (x + 0.24, y + 0.12), (x - 0.24, y + 0.12)], closed=True, color=DARK, fill=tint(colour, 0.1), width=1.0)
    c.circle((x, y + 0.32), 0.2, color=DARK, fill="white", width=1.0)
    c.text((x, y - 0.27), name, size="small")


def circle(c, at, order):
    r = 1.55
    for k in range(6):
        c.segment(polar(r, 90 + 60 * k, at), polar(r, 150 + 60 * k, at), color="muted", width=1.6)
    for k in sorted(range(6), key=lambda k: -math.sin(math.radians(90 + 60 * k))):
        person(c, polar(r, 90 + 60 * k, at), COATS[order[k]], str(order[k] + 1))


@figure("f7-06-order-of-the-sum-only", size=(FULL, 2.4), kind="drawing",
        alt="Two circles of six people with the numbers 1 to 6. Between them stands an arrow with the words one more move. In the second circle each number stands at another place, and still each number is there once.")
def order(c):
    page(c, FULL, 2.4)
    circle(c, (2.9, 3.0), (0, 1, 2, 3, 4, 5))
    c.arrow((5.6, 3.0), (7.9, 3.0), color=TURN, width=2.0)
    c.text((6.75, 3.45), "one more move")
    new = (4, 5, 3, 1, 2, 0)
    assert sorted(new) == list(range(6)) and all(a != b for a, b in enumerate(new))
    circle(c, (10.6, 3.0), new)
