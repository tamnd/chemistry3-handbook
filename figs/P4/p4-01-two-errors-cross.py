"""P4, Chapter 1, fig:rat-two-errors-cross. The errors of the jumps and of the bend against k h, on logarithmic axes."""

import math

from _p4_01 import FORWARD, HIDDEN, WIDE, frame, page

from chb.figlib import figure

A = 0.005
jumps = lambda q: 100 * A / (math.sqrt(2) * q)         # noqa: E731  percent
bend = lambda q: 100 * q * q / 6                       # noqa: E731
both = lambda q: math.hypot(jumps(q), bend(q))         # noqa: E731
BEST = (3 * A) ** (1 / 3)
assert round(BEST, 2) == 0.25 and round(both(BEST), 1) == 1.8


@figure("p4-01-two-errors-cross", size=(WIDE, 2.75), kind="graph",
        alt="Error of the slope in percent against the product k h, both axes logarithmic. The error of the jumps falls on a straight "
            "line, the error of the bend rises on a steeper one. Their sum has a wide valley with its lowest point at 0.25, 1.8 percent.")
def cross(c):
    page(c, WIDE, 2.75)
    lg = math.log10
    f = frame(c, (-2, 0), (-2, 2), (1.25, 0.85, 9.2, 6.2))
    f.axes("kh", "\\text{error of the slope}", "", "\\%", xticks=(-2, -1, 0), xticklabels=["0.01", "0.1", "1"],
           yticks=(-2, -1, 0, 1, 2), yticklabels=["0.01", "0.1", "1", "10", "100"], over=0.3)
    f.curve(lambda u: lg(jumps(10 ** u)), -2, 0, color=HIDDEN)
    f.curve(lambda u: lg(bend(10 ** u)), lg(0.0245), 0, color=FORWARD, dash="dashed")
    f.curve(lambda u: lg(both(10 ** u)), -2, 0, color="ink", width=0.8)
    f.point(lg(BEST), lg(both(BEST)), color="ink", r=2.6)
    c.label(f(lg(BEST), lg(both(BEST))), "0.25", pos="above", gap=5, tick=True)
    c.text(f(-1.55, lg(jumps(10 ** -1.55))), "the jumps", pos="below left", gap=4, color=HIDDEN)
    c.text(f(-1.03, lg(bend(10 ** -1.03))), "the bend", pos="below right", gap=4, color=FORWARD)
    c.text(f(-1.2, lg(both(10 ** -1.2))), "both together", pos="above right", gap=5)
