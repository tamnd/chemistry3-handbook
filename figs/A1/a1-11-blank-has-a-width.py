"""A1, Chapter 11, fig:cal-blank-width. The readings of a blank and of two glasses with little dye."""

import math

from _a1_11 import ANALYTE, STRUT, WATER, WRONG, page, plot, tint

from chb.figlib import FULL, figure

S0, B0 = 0.0012, 0.05
HILLS = ((0.0, WATER, "nothing"), (0.024, WRONG, "0.024 mg/L"), (0.144, ANALYTE, "0.144 mg/L"))


def hill(m):
    return lambda x: math.exp(-((x - m) / S0) ** 2 / 2)


@figure("a1-11-blank-has-a-width", size=(FULL, 2.3), aspect="auto", kind="graph",
        alt="Three hills of the same width over an axis of signals. The grey hill of the empty glass has its middle at 0. The red hill of 0.024 milligrams per litre has it at 0.0012, and the two overlap almost fully. The "
            "blue hill of 0.144 stands alone at 0.0072.")
def hills(c):
    page(c, FULL, 2.3)
    f = plot(c, (0.6, 1.25, 13.0, 4.9), (-0.004, 0.0115), (0, 1.12), (-0.003, 0, 0.003, 0.006, 0.009), (), "signal", "how often", xl=("$-0.003$", "0", "0.003", "0.006", "0.009"))
    n = 90
    for v, ink, words in HILLS:
        m, g = B0 * v, hill(B0 * v)
        xs = [m - 4 * S0 + 8 * S0 * k / n for k in range(n + 1)]
        xs = [x for x in xs if x > -0.004]
        if ink != WRONG:
            c.polygon([tuple(f(xs[0], 0)), *[tuple(f(x, g(x))) for x in xs], tuple(f(xs[-1], 0))], fill=tint(ink, 0.75), color=None)
    for v, ink, words in HILLS:
        m, g = B0 * v, hill(B0 * v)
        f.curve(g, max(-0.004, m - 4 * S0), m + 4 * S0, color=ink, width=2.0)
    c.text(tuple(f(-0.0011, 0.72)), STRUT + "nothing", pos="left", color=WATER)
    c.text(tuple(f(0.0023, 0.75)), STRUT + "0.024 mg/L", pos="right", color=WRONG)
    c.text(tuple(f(0.0083, 0.75)), STRUT + "0.144 mg/L", pos="right", color=ANALYTE)
