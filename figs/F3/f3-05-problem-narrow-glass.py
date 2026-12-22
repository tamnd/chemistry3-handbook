"""F3, Chapter 5, fig:bud-problem-narrow-glass. A glass of 5 cm and a jug of 10 cm, to one scale."""

from math import pi

from _f3_05 import MEAN, READ

from chb.figlib import WIDE, figure, tint


@figure("f3-05-problem-narrow-glass", size=(WIDE, 2.4), kind="apparatus",
        alt="Two vessels to one scale. A glass, 5 centimetres wide, with its mark for 200 millilitres at a height of 10.2 centimetres. A jug, 10 "
            "centimetres wide, with its mark for 500 millilitres at 6.4 centimetres.")
def problem_narrow_glass(c):
    c.segment((-4, 0), (22, 0), color="muted", width=0.7)
    for x, wide, volume, top in ((0, 5, 200, 12.2), (13.5, 10, 500, 8.8)):
        h, r = volume / (pi * wide ** 2 / 4), wide / 2
        c.polygon([(x - r, 0), (x + r, 0), (x + r, h), (x - r, h)], color=None, fill=tint(READ, 0.6))
        c.path([(x - r, top), (x - r, 0), (x + r, 0), (x + r, top)], width=1.1)
        c.segment((x - r, h), (x - r + 1.2, h), color=MEAN, width=1.6)
        c.text((x + r + 0.3, h), f"{volume} mL", pos="right", gap=0, color=MEAN)
        c.arrow((x, 2.2), (x - r + 0.05, 2.2), width=0.8)
        c.arrow((x, 2.2), (x + r - 0.05, 2.2), width=0.8)
        c.text((x, 3.0), f"{wide} cm")
