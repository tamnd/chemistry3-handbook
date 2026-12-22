"""P1, Chapter 11, fig:sha-tip-triangle. Two balloons that are tied and the triangle of the knot and the two tips, for the example of the home lab. To scale."""

import math

from _p1_11 import MARK, balloons

from chb.figlib import WIDE, figure

L, T = 18.0, 29.0                                           # cm, the numbers of the example
HALF = math.asin(T / (2 * L))
assert round(math.degrees(HALF), 1) == 53.7 and round(2 * math.degrees(HALF)) == 107


@figure("p1-11-tip-triangle", size=(WIDE, 2.6), kind="drawing",
        alt="Two balloons tied at one knot spread to the left and to the right. A line from the knot to the tip of each balloon has the "
            "length L, 18.0 cm. A line t of 29.0 cm joins the two tips. A dashed line from the knot to its middle cuts the angle "
            "theta into two halves and the triangle into two triangles with a right angle.")
def tip_triangle(c):
    c.fixed = 1.0
    s = 4.4 / L
    x, y = s * T / 2, s * L * math.cos(HALF)
    reach = 1.75
    balloons(c, [(-math.sin(HALF), math.cos(HALF), 0), (math.sin(HALF), math.cos(HALF), 0)], turn=0, tilt=0, scale=s * L / reach, width=0.36, start=0.02)
    for k in (-1, 1):
        c.segment((0, 0), (k * x, y), width=1.2)
        c.point((k * x, y), r=2.4, color="ink")
    c.segment((-x, y), (x, y), width=1.2, color=MARK)
    c.segment((0, 0), (0, y), width=0.9, dash="dashed")
    c.path([(0, y - 0.24), (0.24, y - 0.24), (0.24, y)], width=0.8)
    c.arc((0, 0), 0.95, 90 - math.degrees(HALF), 90, width=1.0, color=MARK)
    c.label((0.42, 1.2), r"\theta/2", pos="center", color=MARK)
    c.label((0, y + 0.12), r"t = 29.0\ \mathrm{cm}", pos="above", color=MARK)
    c.label((0.5 * x, 0.5 * y - 0.85), r"L = 18.0\ \mathrm{cm}", pos="right", gap=0)
    c.text((0, -0.12), "knot", pos="below")
    c.view(-4.6, 4.6, -0.75, y + 1.4)
