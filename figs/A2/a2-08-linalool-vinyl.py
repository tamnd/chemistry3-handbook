"""A2, Chapter 8, fig:cpl-linalool-vinyl. The measured signal of X in linalool with its tree."""

from _a2_08 import AXIS, BIG, FULL, GREY, SMALL, STRUT, branches, figure, measured, page, places, sheet

LEFT, RIGHT = 5.962, 5.872


@figure("a2-08-linalool-vinyl", size=(FULL, 3.4), aspect="auto", kind="spectrum",
        alt="A measured signal near 5.92 ppm with four lines of nearly the same height. Above it is a tree with the steps 17.4 and 10.8 Hz, and dotted lines go from "
            "its four ends down to the four lines.")
def signal(c):
    page(c, FULL, 3.4)
    s = sheet(c, (0.6, 10.6, 1.15, 4.6), LEFT, RIGHT, (5.96, 5.94, 5.92, 5.90, 5.88), axis=AXIS)
    high = measured(c, s, 1138)
    ls = places(1138, LEFT, RIGHT)
    unit = 10 / ((LEFT - RIGHT) * 500)
    ends, y = branches(c, s.x((ls[0] + ls[-1]) / 2), 8.45, 0.9, (17.4, 10.8), unit)
    for (x, _), v in zip(ends, ls, strict=True):
        c.segment((x, y - 0.08), (s.x(v), s.y(high(v)) + 0.1), color=GREY, width=0.7, dash="dotted")
    c.text((10.9, 7.75), STRUT + "17.4 Hz", color=BIG, pos="right", gap=0)
    c.text((10.9, 6.55), STRUT + "10.8 Hz", color=SMALL, pos="right", gap=0)
    c.text((10.9, 3.0), STRUT + "measured", color=GREY, pos="right", gap=0)
