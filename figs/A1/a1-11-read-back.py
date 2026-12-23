"""A1, Chapter 11, fig:cal-read-back. From the strip of a reading through the strip of the line down to the amount."""

import math

from _a1_11 import A0, ANALYTE, B, C, STRUT, TITRANT, back, band, page, plot, tint

from chb.figlib import FULL, figure

BIG, Y = 0.048, 0.231                                        # forty times the scatter of the example
AT = (Y - A0) / B
U = back(AT, 1, 6, 5, 70, BIG, B)
assert round(AT, 1) == 4.6 and round(U / 40, 3) == 0.026


def half(t):
    return BIG * math.sqrt(1 / 6 + (t - 5) ** 2 / 70)


@figure("a1-11-read-back", size=(FULL, 2.85), aspect="auto", kind="graph",
        alt="A plot with a line and a blue strip around it that is narrowest near 5 milligrams per litre. From the signal 0.231 a brown strip goes across to the line. Under the place where they cross a thick brown "
            "bar lies on the axis, with its middle at 4.6.")
def read(c):
    page(c, FULL, 2.85)
    f = plot(c, (1.4, 1.45, 13.0, 6.3), (0, 10.3), (0, 0.55), range(0, 11, 2), (0, 0.1, 0.2, 0.3, 0.4, 0.5), "mg/L", "signal")
    f_line = lambda t: A0 + B * t
    c.polygon([tuple(f(0, Y - BIG)), tuple(f(AT, Y - BIG)), tuple(f(AT, Y + BIG)), tuple(f(0, Y + BIG))], fill=tint(TITRANT, 0.75), color=None)
    band(f, f_line, half, 0, 10.3, ANALYTE, 0.72)
    f.curve(f_line, 0, 10.3, color=ANALYTE, width=1.6)
    c.segment(tuple(f(0, Y)), tuple(f(AT, Y)), color=TITRANT, width=1.4)
    c.arrow(tuple(f(AT, Y)), tuple(f(AT, 0.018)), color=TITRANT, width=1.6)
    for s in (-1, 1):
        c.segment(tuple(f(AT + s * U, A0 + B * (AT + s * U))), tuple(f(AT + s * U, 0)), color=TITRANT, width=0.8, dash="dashed")
    a, b = f(AT - U, 0), f(AT + U, 0)
    c.segment((a[0], a[1] + 0.06), (b[0], b[1] + 0.06), color=TITRANT, width=6)
    c.text((1.75, f(0, Y)[1] + 0.28), STRUT + "0.231", pos="right", color=TITRANT)
    c.text((1.75, f(0, 0.34)[1]), STRUT + "the strip of the reading", pos="right", color=TITRANT)
    c.text(tuple(f(9.9, 0.30)), STRUT + "the strip of the line", pos="left", color=ANALYTE)
    c.text(tuple(f(AT + U + 0.15, 0.035)), STRUT + "the answer, with its bar", pos="right", color=TITRANT)
    assert len(C) == 6
