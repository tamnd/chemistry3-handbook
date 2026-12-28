"""P8, Chapter 8: thirty measured points of the tension, two straight lines and the place where they meet."""

from _p8_08 import EDGE, FLAT, FULL, KINK, LEFT, SEAT, TENSION, WRONG, curve, dot, figure, math, page, plot, says, words


def left(x):
    return LEFT[1] + LEFT[0] * math.log10(x)


def right(x):
    return FLAT[1] + FLAT[0] * math.log10(x)


assert round(KINK, 1) == 8.3 and round(right(KINK), 1) == 39.8 and abs(left(KINK) - right(KINK)) < 1e-9


@figure("p8-08-kink-of-sds", size=(FULL, 3.4), kind="graph",
        alt="The surface tension of soap water against the amount of soap on a logarithmic scale from 2 to 80 millimoles per litre. "
            "Thirty measured points fall steeply and then run nearly level. A line through the left points and a line through the right "
            "points meet at 8.3 millimoles per litre and 39.8 millinewtons per metre.")
def kink(c):
    page(c, FULL, 3.4)
    at = plot(c, (1.3, 1.5, 12.8, 7.3), (2, 80), (30, 60), (2, 5, 10, 20, 50), (30, 40, 50, 60), "soap, mmol/L",
              "surface tension, mN/m", grid=True, logx=True)
    curve(c, at, left, 2.7, 10.2, WRONG, 1.5, log=True)
    curve(c, at, right, 5.2, 80, SEAT, 1.5, log=True)
    for x, y in TENSION:
        if x >= 2:
            dot(c, at(x, y), r=2.7, colour=EDGE)
    p = at(KINK, right(KINK))
    c.segment(p, at(KINK, 30), color="ink", width=1.1, dash="dashed")
    c.circle(p, 0.2, color="ink", width=1.4)
    words(c, p[0] + 0.15, 2.1, ["the two lines meet", "at 8.3 mmol/L"], pos="right")
    words(c, at(3.6, 60)[0], at(3.6, 55)[1], "line through nine points", pos="right", colour=WRONG)
    words(c, at(24, 44)[0], at(24, 41.5)[1], "line through eighteen points", colour=SEAT)
    says(c, 12.9, 0.3, "measured")
