"""F2, Chapter 4, fig:wei-lowest-point. The curve in a cylinder of 100 mL: the lowest point counts, and not the rim."""

from _f2_04 import PUSH, WATER
from _f2_04_glass import area, tube

from chb.figlib import WIDE, figure

R, ML = 14.0, 1000 / area(28.0)            # mm, and the height of 1 mL in mm
RISE = 3.2
assert abs(ML - 1.624) < 0.001 and abs(RISE / ML - 1.97) < 0.01


@figure("f2-04-lowest-point", size=(WIDE, 2.75), kind="apparatus",
        alt="A piece of a measuring cylinder with marks from 60 to 70 millilitres, enlarged. The surface of the water is a curve. Its lowest "
            "point is at 65.0 millilitres. At the wall the water stands at 67 millilitres.")
def lowest_point(c):
    def y(v):
        return (v - 60) * ML
    tube(c, 0, R, y(59), y(70.6), level=y(65), rise=RISE)
    for v in range(60, 71):
        n = 7 if v % 5 == 0 else 3.6
        c.segment((-R, y(v)), (-R + n, y(v)), width=0.8)
        if v % 5 == 0:
            c.text((-R, y(v)), f"{v}", pos="left", gap=4)
    c.text((-R - 3.6, y(70.9)), "mL", pos="above", gap=1)
    c.path([(-R, y(65)), (R + 3, y(65))], color=WATER, width=0.8, dash="dashed")
    c.path([(R + 8.5, y(65)), (R + 3.4, y(65))], color=WATER, width=1.0, arrow="->")
    c.text((R + 9, y(65)), "lowest point, 65.0 mL", pos="right", color=WATER, gap=2)
    c.path([(R + 8.5, y(65) + RISE), (R + 0.9, y(65) + RISE)], color=PUSH, width=1.0, arrow="->")
    c.text((R + 9, y(65) + RISE + 0.4), "edge at the wall, 67 mL", pos="right", color=PUSH, gap=2)
