"""F2, Chapter 4, fig:wei-tenth. A burette between 24 and 25 mL, and one of its divisions cut into ten by the eye."""

from _f2_04 import PUSH, WATER, tint
from _f2_04_glass import area, tube

from chb.figlib import WIDE, figure

READING = 24.36
ML = 1000 / area(11.5)                    # mm for 1 mL
assert abs(0.1 * ML - 0.963) < 0.001


@figure("f2-04-tenth-of-a-division", size=(WIDE, 2.9), kind="apparatus",
        alt="Left: a piece of a burette with marks from 24 down to 25 millilitres, and water with its lowest point between 24.3 and 24.4. Right: this "
            "division enlarged, with nine thin lines between the marks. The lowest point is six tenths of the way down, at 24.36 millilitres.")
def tenth(c):
    def y(v):
        return -(v - 24) * ML * 2.6
    R = 5.75 * 1.6
    tube(c, 0, R, y(25.12), y(23.75), level=y(READING), rise=4.0)
    for i in range(11):
        v = 24 + i / 10
        n = 9 if i % 10 == 0 else (6.5 if i == 5 else 4.5)
        c.segment((-R, y(v)), (-R + n, y(v)), width=0.8)
        if i in (0, 3, 4, 10):
            c.text((-R, y(v)), f"{v:.1f}" if i % 10 else f"{v:.0f}", pos="left", gap=4)
    x0, x1, lo, hi = 24, 44, y(25.0), y(24.1)

    def z(t):
        return hi + (lo - hi) * t
    c.polygon([(x0, lo - 0.6), (x1, lo - 0.6), (x1, z(0.6)), (x0, z(0.6))], fill=tint(WATER, 0.72), color=None)
    for t in range(1, 10):
        c.segment((x0, z(t / 10)), (x0 + 6, z(t / 10)), color="muted", width=0.5)
    for t, words in ((0, "24.3"), (1, "24.4")):
        c.segment((x0, z(t)), (x0 + 12, z(t)), width=1.2)
        c.text((x1, z(t)), words, pos="right", gap=4)
    c.segment((x0, z(0.6)), (x1, z(0.6)), color=WATER, width=1.4)
    c.text((x1, z(0.6)), f"{READING:.2f}", pos="right", color=PUSH, gap=4)
    c.segment((x0, lo - 0.6), (x0, hi + 1), width=1.1)
    c.path([(R + 0.8, y(24.3)), (x0 - 1, hi)], color="muted", width=0.6, dash="dashed")
    c.path([(R + 0.8, y(24.4)), (x0 - 1, lo)], color="muted", width=0.6, dash="dashed")
    c.text((-R - 3, y(23.75)), "mL", pos="left", gap=4)
