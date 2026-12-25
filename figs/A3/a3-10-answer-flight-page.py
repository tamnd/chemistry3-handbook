"""A3, Chapter 10: answer flight page."""

import math

from _a3_10 import ANALYTE, INK, WRONG, Graph, ion, lines, other, page, words
from chb.figlib import FULL, figure


@figure("a3-10-answer-flight-page", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="The root of mass over charge against time from 7 to 10.5 microseconds. The two known ions, 10.4915 at 7.460 and "
            "13.9674 at 9.912, lie on a line. The third ion at 10.111 lies on the same line at 14.25, which is 203.05 in mass over "
            "charge.")
def answer_flight_page(c):
    page(c, FULL, 2.7)
    g = Graph(c, (7, 10.6), (9.5, 15), (1.3, 1.35, 11.3, 4.5), [7, 8, 9, 10], [10, 11, 12, 13, 14, 15], "time, µs", r"$\sqrt{m/z}$")
    k, t0 = 1.41758, 0.059
    c.segment(g(7, k * (7 - t0)), g(10.55, k * (10.55 - t0)), color=INK, width=1.2)
    for t, m, s in ((7.460, 110.0712, "110.0712"), (9.912, 195.0877, "195.0877")):
        x, y = g(t, math.sqrt(m))
        ion(c, x, y, 0.12)
        words(c, x + (0.2 if t < 9 else 0), y + (-0.28 if t < 9 else 0.65), s, ANALYTE, "right" if t < 9 else "left")
    x, y = g(10.111, k * (10.111 - t0))
    c.path([g(10.111, 9.5), (x, y), g(7, k * (10.111 - t0))], color=WRONG, width=0.9, dash="dashed")
    other(c, x, y, 0.12, WRONG)
    lines(c, x - 0.25, y - 1.4, ["$14.249^2 = 203.05$", "10.111 µs"], WRONG, "left")
    words(c, *g(8.5, 10.6), "one step of 1 µs is 1.4176", "mutedtext", "right")
