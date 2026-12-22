"""F1, Chapter 2, fig:lgs-emanation-line. The logarithms of the eight currents with the best line, and what is left of them."""

import math

from _f1_02 import BLUE, GREEN, THORON, emanation, line_of

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-02-emanation-line", size=(FULL, 3.5), kind="graph",
        alt="Above are eight points of ln of the current, from 0 to minus 4, against the time from 0 to 360 seconds. A line with a half-life of 60.6 seconds "
            "runs through them, and a dashed line with 55.8 seconds runs below the last points. In the graph below, the rests of the points go up "
            "and down between minus 0.22 and plus 0.18.")
def emanation_line(c):
    ts, cs = emanation()
    ys = [math.log(v) for v in cs]
    m, b, _, rest = line_of(ts, ys)
    f = ph.Frame(c, (0, 380), (-5, 0.2), box=(0, 4.8, 17.4, 12.4))
    f.axes("", "", "", "", xticks=(0, 60, 120, 180, 240, 300, 360), xticklabels=("",) * 7, yticks=(-5, -4, -3, -2, -1, 0), over=0.3)
    c.text((0.4, 13.0), "ln of the current", pos="right", gap=0)
    c.path([f(0, 0), f(375, -math.log(2) / THORON * 375)], color=BLUE, width=1.2, dash="dashed")
    c.path([f(0, b), f(375, b + m * 375)], color=GREEN, width=1.7)
    c.points(f.pts(ts, ys), color="ink", r=2.8)
    c.label(f(296, b + m * 296), r"60.6\,\mathrm{s}", pos="above right", gap=4, color=GREEN)
    c.label(f(296, -math.log(2) / THORON * 296), r"55.8\,\mathrm{s}", pos="below left", gap=4, color=BLUE)
    g = ph.Frame(c, (0, 380), (-0.3, 0.3), box=(0, 0, 17.4, 3.4))
    g.axes("t", "", r"\mathrm{s}", "", xticks=(0, 60, 120, 180, 240, 300, 360), yticks=(-0.2, 0, 0.2), yticklabels=("-0.2", "0", "0.2"), over=0.3)
    c.text((0.4, 4.05), "what is left", pos="right", gap=0)
    c.segment(g(0, 0), g(380, 0), color=GREEN, width=1.3)
    for t, d in zip(ts, rest, strict=True):
        c.segment(g(t, 0), g(t, d), color="muted", width=0.8)
    c.points(g.pts(ts, rest), color="ink", r=2.6)
