"""F3, Chapter 3, fig:sca-lab-syringe. The three steps of one fill: past the mark, back to the mark, into the cup."""

import math

from _f3_03 import MEAN, READ, tint

from chb.figlib import BACK, FULL, figure

R = 0.75                                               # the radius of the barrel, in cm; the drawing has one scale
CM = 1 / (math.pi * R * R)                             # the length of 1 mL in the barrel, in cm
assert abs(10 * CM - 5.66) < 0.005
LONG = 11.5 * CM                                       # the length of the barrel


def syringe(c, x, y, d, volume, bubble=0.0):
    """A syringe whose barrel ends at the tip (x, y); d = 1 has the tip above, d = -1 below. The plunger is at volume."""
    def p(u, v):                                       # u across, v along the barrel, away from the tip
        return (x + u, y - d * v)

    if volume > bubble:
        c.polygon([p(-R, bubble * CM), p(R, bubble * CM), p(R, volume * CM), p(-R, volume * CM)], color=None,
                  fill=tint(READ, 0.6))
    if volume and not bubble:                          # no air is left, so the tip is full too
        c.polygon([p(-0.2, 0.02), p(0.2, 0.02), p(0.2, -0.85), p(-0.2, -0.85)], color=None, fill=tint(READ, 0.6))
    v = volume * CM
    c.polygon([p(-R, v), p(R, v), p(R, v + 0.45), p(-R, v + 0.45)], color=None, fill="muted")
    c.polygon([p(-0.22, v + 0.45), p(0.22, v + 0.45), p(0.22, v + LONG + 0.5), p(-0.22, v + LONG + 0.5)], width=0.7,
              fill="white")
    c.segment(p(-0.9, v + LONG + 0.5), p(0.9, v + LONG + 0.5), width=1.8)
    c.path([p(-R, LONG), p(-R, 0), p(-0.2, 0), p(-0.2, -0.9), p(0.2, -0.9), p(0.2, 0), p(R, 0), p(R, LONG)], width=1.0)
    c.segment(p(-1.3, LONG), p(1.3, LONG), width=1.4)
    for k in range(11):
        c.segment(p(R, k * CM), p(R - (0.6 if k % 5 == 0 else 0.35), k * CM), width=0.6)


@figure("f3-03-lab-syringe", size=(FULL, 3.1), kind="apparatus",
        alt="Three drawings of one fill. First: the syringe has its tip up and its plunger past the mark of 10 "
            "millilitres, with a bubble of air at the tip. Second: the tip is still up, the bubble is gone and the "
            "plunger is at the mark. Third: the tip points down into a cup on a kitchen scale, the plunger is at the end, "
            "and the display shows 9.98 grams.")
def lab_syringe(c):
    c.segment((0, 0), (39, 0), color="muted", width=0.8, layer=BACK)
    top = 15.4
    syringe(c, 5, top, 1, 10.9, bubble=0.9)
    c.text((6.1, top - 0.25), "air", pos="right", gap=2)
    c.text((6.4, top - 10.9 * CM), "past the mark", pos="right", gap=2)
    syringe(c, 18, top, 1, 10)
    c.segment((19.0, top - 10 * CM), (21.4, top - 10 * CM), width=1.0, color=MEAN, dash="dashed")
    c.text((21.4, top - 10 * CM), "10 mL", pos="right", gap=2, color=MEAN)
    c.path([(27, 0), (39, 0), (39, 2.2), (27, 2.2)], closed=True, width=1.0, fill=tint("muted", 0.8))
    c.path([(30.2, 0.45), (35.8, 0.45), (35.8, 1.8), (30.2, 1.8)], closed=True, width=0.6, fill="white")
    c.text((33, 1.12), "9.98 g", pos="center")
    c.segment((28, 2.55), (38, 2.55), width=2.0)
    c.polygon([(30.05, 2.7), (35.95, 2.7), (36.03, 3.35), (29.97, 3.35)], color=None, fill=tint(READ, 0.6))
    c.path([(29.3, 9.7), (30.1, 2.7), (35.9, 2.7), (36.7, 9.7)], width=1.0)
    syringe(c, 33, 8.6, -1, 0)
    for x, words in ((5, "1. fill it too full"), (18, "2. push back to the mark"), (33, "3. empty it and read")):
        c.text((x, -1.3), words, pos="center")
