"""P3, Chapter 6, fig:gib-ten-times-the-pressure. Equal steps of G for equal factors of the pressure."""

import math

from _p3_06 import FREE, GREY, HEAT, T25, R, dot, page, ph, say

from chb.figlib import FULL, figure

H = 3.0
STEP = R * T25 * math.log(10) / 1000
assert round(STEP, 2) == 5.71


@figure("p3-06-ten-times-the-pressure", size=(FULL, H), kind="graph",
        alt="The Gibbs energy of a gas against its pressure, zero at 1 bar. Each mark of the pressure axis is ten times the one before: 0.01, 0.1, 1, 10 and 100 bar. The points lie on a straight line, and a staircase of "
            "four equal steps of 5.71 kilojoules joins them.")
def stairs(c):
    page(c, FULL, H)
    f = ph.Frame(c, (-2.2, 2.2), (-13, 13), box=(1.3, 0.75, 11.2, 6.75))
    f.axes("p", "G", "bar", "kJ", xticks=(-2, -1, 0, 1, 2), xticklabels=("0.01", "0.1", "1", "10", "100"), yticks=(-10, -5, 0, 5, 10), over=0.25, grid=False)
    f.curve(lambda x: STEP * x, -2.15, 2.15, color=HEAT)
    for k in range(-2, 2):
        a, b, d = f(k, STEP * k), f(k + 1, STEP * k), f(k + 1, STEP * (k + 1))
        c.segment(a, b, color=GREY, width=0.9, dash="dashed")
        c.arrow(b, d, color=FREE, width=1.8)
        say(c, a[0] + 0.7 * (b[0] - a[0]), a[1], r"$\times 10$", "mutedtext", "above", gap=3, size="footnotesize")
        say(c, b[0], (b[1] + d[1]) / 2, "5.71 kJ", FREE, "right", gap=4, size="footnotesize")
    for k in range(-2, 3):
        dot(c, f(k, STEP * k), HEAT)
