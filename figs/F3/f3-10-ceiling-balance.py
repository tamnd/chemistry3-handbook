"""F3, Chapter 10, fig:odd-ceiling-balance. The least spread of five readings when one is at the distance d."""

import math

from _f3_10 import FAR, READ, farthest, near, tint

from chb.figlib import FULL, figure

D = 4.0


def square(c, x0, side, colour):
    c.polygon([(x0, 0), (x0 + side, 0), (x0 + side, side), (x0, side)], fill=tint(colour, 0.6), color=colour, width=0.7)


@figure("f3-10-ceiling-balance", size=(FULL, 2.7), kind="drawing",
        alt="A straight beam on a wedge, the mean. On the right, at the distance d, sits one reading, with a large square of side d on the beam. "
            "On the left, at a quarter of d, sit four readings, each with a small square of side d over 4. The large square has the area "
            "d squared, the four small ones together d squared over 4.")
def ceiling_balance(c):
    assert near(farthest([-1, -1, -1, -1, 4]), 1.79, 2) and near(math.sqrt(5) / 4, 0.56, 2)
    c.segment((-D / 4 - 3.7, 0), (D + 1.2, 0), width=1.1)
    c.polygon([(0, 0), (-0.3, -0.55), (0.3, -0.55)], fill="ink", color="ink", width=0.4)
    c.text((0, -0.85), "mean of the five", pos="center", gap=0)
    square(c, 0, D, FAR)
    for k in range(4):
        x0, y0 = -D / 4, k * D / 4
        c.polygon([(x0, y0), (0, y0), (0, y0 + D / 4), (x0, y0 + D / 4)], fill=tint(READ, 0.6), color=READ, width=0.7)
        c.point((-D / 4, 0.12 + 0.24 * k), color=READ, r=2.8)
    c.point((D, 0.12), color=FAR, r=2.8)
    c.label((D / 2, D / 2), "d^2", pos="center", color=FAR)
    c.text((-D / 4 - 0.25, 1.9), "4 squares of $(d/4)^2$,", pos="left", color=READ, gap=0)
    c.text((-D / 4 - 0.25, 1.4), "together $d^2/4$", pos="left", color=READ, gap=0)
    c.text((-D / 4 - 0.25, 0.45), "four readings", pos="left", color=READ, gap=0)
    c.text((D + 0.25, 0.35), "one reading", pos="right", color=FAR, gap=0)
    c.arrow((0.35, -0.35), (D, -0.35), color="muted", width=0.7, both=True)
    c.label((D / 2 + 0.2, -0.35), "d", pos="below", gap=3)
    c.arrow((-D / 4, -0.35), (-0.35, -0.35), color="muted", width=0.7, both=True)
    c.label((-D / 4 - 0.05, -0.35), "d/4", pos="left", gap=3)
