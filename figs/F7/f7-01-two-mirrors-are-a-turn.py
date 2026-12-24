"""F7, Chapter 1, fig:kal-turn-by-mirrors. A hand, its picture in a mirror, and the picture of the picture in a second mirror."""

import math

from _f7 import MIRROR, TURN, around, page
from _f7_01 import DARK, SHADE, mirror_top, polar

from chb.figlib import FULL, figure

ANGLE, START, FAR = 50, 22, 3.0
HAND = [(-0.36, -0.62), (-0.42, 0.05), (-0.4, 0.72), (-0.26, 0.74), (-0.22, 0.12), (-0.17, 0.12), (-0.14, 0.92), (0.0, 0.94), (0.03, 0.14), (0.07, 0.14),
        (0.12, 0.84), (0.26, 0.82), (0.27, 0.08), (0.36, -0.06), (0.62, 0.34), (0.75, 0.24), (0.52, -0.3), (0.3, -0.62)]


def through(p, deg):
    """The place of a point after a mirror that goes through the zero at the angle deg."""
    a = math.radians(2 * deg)
    return p[0] * math.cos(a) + p[1] * math.sin(a), p[0] * math.sin(a) - p[1] * math.cos(a)


@figure("f7-01-two-mirrors-are-a-turn", size=(FULL, 2.6), kind="drawing",
        alt="Two mirrors from the top meet at an angle alpha. A right hand stands between them. The first mirror gives a left hand under it. The second mirror makes a right hand of that one again, on the other side. A blue arrow leads from the first hand to the last one, by twice alpha.")
def turn(c):
    page(c, FULL, 2.6)
    hinge = (6.0, 2.45)
    b = math.radians(START - 90)
    first = [(FAR * math.cos(math.radians(START)) + x * math.cos(b) - y * math.sin(b), FAR * math.sin(math.radians(START)) + x * math.sin(b) + y * math.cos(b)) for x, y in HAND]
    second = [through(p, 0) for p in first]
    third = [through(p, ANGLE) for p in second]
    a = math.radians(2 * ANGLE)
    for p, q in zip(first, third, strict=True):
        assert math.isclose(q[0], p[0] * math.cos(a) - p[1] * math.sin(a), abs_tol=1e-9) and math.isclose(q[1], p[0] * math.sin(a) + p[1] * math.cos(a), abs_tol=1e-9)
    mirror_top(c, hinge, 0, 5.6, inner=-1)
    mirror_top(c, hinge, ANGLE, 5.0, inner=1)
    for pts, fill in ((first, SHADE), (second, "#FBEBD9"), (third, SHADE)):
        c.path([(hinge[0] + x, hinge[1] + y) for x, y in pts], closed=True, color=DARK, fill=fill, width=1.0)
    around(c, hinge, 1.75, START, 2 * ANGLE)
    around(c, hinge, 0.8, 0, ANGLE, MIRROR, 1.0)
    c.label(polar(1.1, ANGLE / 2, hinge), r"\alpha", pos="center", color=MIRROR)
    c.label(polar(2.15, 85, hinge), r"2\alpha", pos="center", color=TURN)
    c.text((12.6, 2.6), "first mirror", pos="above left", color=MIRROR, gap=0)
    c.text((9.5, 6.1), "second mirror", pos="right", color=MIRROR, gap=4)
    c.text((10.3, 1.25), "picture 1", pos="right", gap=2)
    c.text((3.9, 5.2), "picture 2", pos="left", gap=6)
    c.text((10.4, 4.1), "the hand", pos="right", gap=2)
