"""F2, Chapter 4, fig:wei-problem-eye-below. Problem: a cylinder on a high shelf and an eye below. The line of view is the reader's part."""

from _f2_04 import STEEL, tint
from _f2_04_glass import area, eye, tube

from chb.figlib import WIDE, figure

R, ML = 14.0, 1000 / area(28.0)          # a cylinder of 100 mL, in millimetres; one millilitre is 1.6 mm


@figure("f2-04-problem-eye-below", size=(WIDE, 2.6), kind="apparatus",
        alt="A measuring cylinder with water stands on a shelf at a wall. On the left, below the level of the water, an eye looks up at it. No line of view is drawn.")
def eye_below(c):
    floor = -46.0
    c.polygon([(-24, floor - 4), (48, floor - 4), (48, floor), (-24, floor)], fill=tint(STEEL, 0.75), width=0.8)
    c.segment((48, floor - 12), (48, 34), width=1.6, color=STEEL)
    c.segment((-20, floor + 0.8), (20, floor + 0.8), width=2.2)
    tube(c, 0, R, floor + 1, 34, level=0, rise=3.2, closed=True)
    for i in range(-28, 20):
        z = i * ML
        if floor + 3 < z < 32:
            c.segment((-R, z), (-R + (6 if i % 10 == 0 else (4.4 if i % 5 == 0 else 2.6)), z), width=0.7)
    c.point((0, 0), r=2.2)
    c.path([(R + 5.5, 6), (2.2, 0.6)], color="muted", width=0.6, arrow="->")
    c.text((R + 5, 6), "lowest point", pos="right", gap=3)
    c.text((-R, 27), "scale", pos="left", gap=10)
    c.path([(-R - 5.5, 27), (-R - 0.8, 27)], color="muted", width=0.6, arrow="->")
    eye(c, (-64, -38), 30, 4.4)
    c.text((-64, -45), "your eye", pos="below", gap=2)
