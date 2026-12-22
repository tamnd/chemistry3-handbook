"""F2, Chapter 4, fig:wei-dark-liquids. A clear and a dark liquid at the same height."""

COLOURS = "real"

from _f2_04 import PUSH, WATER
from _f2_04_glass import area, curve, tube

from chb.figlib import WIDE, figure

ML = 1000 / area(11.5)
DARK = "#4A1236"
LOW, RISE = 18.40, 2.5                    # mL, mm
EDGE = LOW - RISE / ML
assert abs(EDGE - 18.14) < 0.005


@figure("f2-04-dark-liquids", size=(WIDE, 2.6), panels=2, cols=2, kind="apparatus",
        alt="Two pieces of a burette with liquid at the same height. A: in clear water the lowest point of the curve is read, 18.40 millilitres. "
            "B: a dark red liquid hides the curve, and the edge at the wall is read, 18.14 millilitres.")
def dark(a, b):
    def y(v):
        return -(v - 18) * ML
    R = 5.75
    for c, colour, k, cap in ((a, WATER, 0.75, "clear: the lowest point"), (b, DARK, 0.0, "dark: the edge")):
        c.view(-12, 16, y(19.3), y(17.5))
        tube(c, 0, R, y(19.25), y(17.55), level=y(LOW), rise=RISE, colour=colour, k=k)
        if colour == DARK:
            c.path([*curve(R, y(LOW), RISE), (R, y(LOW) + RISE), (-R, y(LOW) + RISE)], closed=True, fill=DARK, color=DARK)
        for i in range(-4, 13):
            v = 18 + i / 10
            n = 5 if i % 10 == 0 else 2.4
            c.segment((-R, y(v)), (-R + n, y(v)), width=0.7, color="white" if colour == DARK and v > EDGE else "ink")
            if i % 10 == 0:
                c.text((-R, y(v)), f"{v:.0f}", pos="left", gap=4)
        v, col = (LOW, WATER) if colour == WATER else (EDGE, PUSH)
        c.path([(R + 5, y(v)), (R + 0.7, y(v))], color=col, width=1.0, arrow="->")
        c.text((R + 5.2, y(v)), f"{v:.2f}", pos="right", color=col, gap=2)
        c.caption = cap
