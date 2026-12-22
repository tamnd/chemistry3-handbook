"""F1, Chapter 5, fig:are-ans-sketch-area. The answer to exr:are-sketch-area."""

from _f1_05 import AREA, CURVE, GAP, trapezoids

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph


def height(x):
    return 2 if x < 2 else 4 - x


def area(x):
    return 2 * x if x < 2 else 6 - (4 - x) ** 2 / 2


@figure("f1-05-ans-sketch-area", size=(FULL, 2.6), kind="graph",
        alt="Left: the height with the area above the axis up to x = 4 in green, 6 units, and the area below the axis from 4 to 6 in red, "
            "minus 2 units. Right: the area up to here. It climbs in a straight line to 4 at x = 2, bends to its top of 6 at x = 4 "
            "and falls to 4 at x = 6.")
def ans_sketch_area(c):
    assert (area(2), area(4), area(6)) == (4, 6, 4) and all(abs(trapezoids(height, 6000, 0, x) - area(x)) < 1e-5 for x in (1, 3, 4, 5, 6))
    f = ph.Frame(c, (0, 6.4), (-2.4, 2.6), box=(0, 0, 6.4, 5.4))
    c.polygon([f(0, 0), f(0, 2), f(2, 2), f(4, 0)], fill=tint(AREA, 0.65), color="none", width=0)
    c.polygon([f(4, 0), f(6, -2), f(6, 0)], fill=tint(GAP, 0.6), color="none", width=0)
    f.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(-2, -1, 0, 1, 2), over=0.3)
    c.segment(f(0, 0), f(6.4, 0), color="muted", width=0.9)
    c.path([f(0, 2), f(2, 2), f(6, -2)], color=CURVE, width=1.8)
    c.label(f(1.5, 0.5), "+6", pos="center", color=AREA)
    c.label(f(5.5, -0.5), "-2", pos="center", color=GAP)
    c.label((-0.4, 6.3), "f", pos="right", gap=0)
    c.label((6.4, -1.2), "x", pos="left", gap=0)
    g = ph.Frame(c, (0, 6.4), (0, 7.2), box=(8.6, 0, 15.0, 5.4))
    g.axes("", "", "", "", xticks=(0, 1, 2, 3, 4, 5, 6), yticks=(0, 1, 2, 3, 4, 5, 6, 7), over=0.3)
    c.curve([g(0.05 * i, area(0.05 * i)) for i in range(121)], color=AREA, width=1.8)
    for x in (2, 4, 6):
        c.point(g(x, area(x)), color=AREA, r=2.6)
    c.text((8.1, 6.3), "area from 0 up to here", pos="right", gap=0)
    c.label((15.0, -1.2), "x", pos="left", gap=0)
