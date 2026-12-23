"""P3, Chapter 10, fig:mix-problem-vapour-to-excess. The parts of the pressure over an invented pair, and paper for the excess."""

import math

from _p3 import page
from _p3_10 import FIRST, SECOND, R, pl, tick_list

from chb.figlib import FULL, figure

H = 3.0
W = 4500 / (R * 300)


def q(x):
    return 200 * x * math.exp(W * (1 - x) ** 2)


def r(x):
    return 120 * (1 - x) * math.exp(W * x ** 2)


assert [(round(q(x)), round(r(x))) for x in (0.25, 0.5, 0.75)] == [(138, 101), (157, 94), (168, 83)]


@figure("p3-10-problem-vapour-to-excess", size=(FULL, H), kind="graph",
        alt="Left, the pressures of Q and R in millimetres of mercury against the mole fraction of Q at 300 kelvin. Q rises steeply from 0 and "
            "ends at 200. R starts at 120, falls slowly and ends at 0. Dots stand at 0.25, 0.50 and 0.75: Q has 138, 157 and 168, and "
            "R has 101, 94 and 83. Right, empty paper for the excess Gibbs energy from 0 to 1.5 kilojoules per mole.")
def vapour_to_excess(c):
    page(c, FULL, H)
    f = pl.Frame(c, (0, 1), (0, 200), box=(1.0, 0.9, 6.4, 6.7))
    f.axes(r"x_{\mathrm{Q}}", "p", "", "mmHg", xticks=(0, 0.25, 0.5, 0.75, 1), yticks=(0, 50, 100, 150, 200), over=0.2)
    for fn, colour, dash, name in ((q, FIRST, "solid", "Q"), (r, SECOND, "dashed", "R")):
        f.curve(fn, color=colour, dash=dash)
        for x in (0.25, 0.5, 0.75):
            c.points([f(x, fn(x))], r=2.4, color=colour)
            c.text(f(x, fn(x)) + (0, 0.1), f"{fn(x):.0f}", pos="above", color=colour, size="footnotesize")
        c.text(f(0.9, fn(0.9)) + (0, 0.08), name, pos="above", color=colour)
    f2 = pl.Frame(c, (0, 1), (0, 1.5), box=(8.4, 0.9, 12.3, 6.7))
    for x in tick_list(0, 1, 0.125):
        c.segment(f2(x, 0), f2(x, 1.5), color="light", width=0.3)
    for y in tick_list(0, 1.5, 0.125):
        c.segment(f2(0, y), f2(1, y), color="light", width=0.3)
    f2.axes(r"x_{\mathrm{Q}}", r"G^{\mathrm{E}}_{\mathrm{m}}", "", "kJ/mol", xticks=(0, 0.5, 1), yticks=(0, 0.5, 1, 1.5), over=0.2)
