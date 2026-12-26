"""A3, Chapter 10: clock from two masses."""

import math

from _a3_10 import ANALYTE, INK, WRONG, Graph, ion, lines, other, page, words
from chb.figlib import FULL, figure


@figure("a3-10-clock-from-two-masses", size=(FULL, 2.9), aspect="auto", kind="graph",
        alt="The root of mass over charge against the time from 0 to 8 microseconds. Two known ions, 138.0662 at 6.031 and 195.0877 "
            "at 7.160 microseconds, lie on a straight line that starts at 0.048 microseconds. An unknown ion at 5.390 microseconds "
            "is read from the line and has 110.07.")
def clock_from_two_masses(c):
    page(c, FULL, 2.9)
    g = Graph(c, (0, 8), (0, 16), (1.3, 1.35, 11.3, 4.9), range(0, 9, 2), [0, 4, 8, 12, 16], "time, µs", r"$\sqrt{m/z}$")
    k, t0 = 1.9639, 0.048
    c.segment(g(t0, 0), g(8, k * (8 - t0)), color=INK, width=1.3)
    for t, m in ((6.031, 138.0662), (7.160, 195.0877)):
        x, y = g(t, math.sqrt(m))
        ion(c, x, y, 0.12)
        words(c, x - 0.25, y + 0.2, f"{m}", ANALYTE, "left")
        words(c, x + 0.25, y - 0.2, f"{t:.3f} µs", "mutedtext", "right")
    x, y = g(5.390, k * (5.390 - t0))
    c.path([g(5.390, 0), (x, y), g(0, k * (5.390 - t0))], color=WRONG, width=1.0, dash="dashed")
    other(c, x, y, 0.12, WRONG)
    words(c, g(5.45, 0)[0], g(0, 1.4)[1], "5.390 µs", WRONG, "right")
    words(c, g(0.4, 0)[0], y + 0.3, "110.07", WRONG, "right")
    lines(c, *g(0.5, 14.6), ["blue: two ions that you know", "red: the third is read from the line"], pos="right")
    words(c, *g(1.1, 1.2), "starts at 0.048 µs, a delay of the clock", "mutedtext", "right")
    words(c, 13.1, 0.3, "model", "mutedtext", "left")
