"""P3, Chapter 9, fig:ice-lab-paper. The empty paper for the plot of eight vapour pressures, with the first point."""

import math

from _p3_09 import WORK, dot, page, physics, words

from chb.figlib import FULL, figure

T1, P1 = 293.15, 0.02339


@figure("p3-09-lab-vapour-page", size=(FULL, 3.6), aspect="auto", kind="graph",
        alt="Squared paper. To the right 1000 kelvin divided by the temperature from 1.4 to 3.6, upward the logarithm of the pressure from minus 5 to 6. One point is drawn, at 3.411 and minus 3.755.")
def paper(c):
    page(c, FULL, 3.6)
    x1, y1 = 1000 / T1, math.log(P1)
    assert round(x1, 4) == 3.4112 and round(y1, 3) == -3.755, (x1, y1)
    f = physics.Frame(c, (1.4, 3.6), (-5, 6), box=(1.2, 1.15, 13.1, 8.2))
    for k in range(45):
        x = 1.4 + 0.05 * k
        c.segment(tuple(f(x, -5)), tuple(f(x, 6)), color="#D1D5DB" if k % 4 else "#9CA3AF", width=0.35 if k % 4 else 0.7)
    for k in range(45):
        y = -5 + 0.25 * k
        c.segment(tuple(f(1.4, y)), tuple(f(3.6, y)), color="#D1D5DB" if k % 4 else "#9CA3AF", width=0.35 if k % 4 else 0.7)
    f.axes("", "", "", "", xticks=[1.4 + 0.2 * k for k in range(12)], yticks=list(range(-5, 7)), xticklabels=[f"{1.4 + 0.2 * k:.1f}" for k in range(12)], over=0.2)
    words(c, 7.15, 0.3, r"$1000\,\mathrm{K}/T$")
    words(c, 0.1, 8.75, r"$\ln(p^*/\mathrm{bar})$", pos="right")
    dot(c, f(x1, y1), WORK, 0.09)
    q = f(x1, y1)
    c.path([(q[0] - 1.95, q[1] - 0.3), (q[0] - 0.2, q[1] - 0.3), (q[0] - 0.2, q[1] + 0.3), (q[0] - 1.95, q[1] + 0.3)], closed=True, fill="white", color=None)
    words(c, q[0] - 0.25, q[1], "first point", WORK, pos="left", size="small")
