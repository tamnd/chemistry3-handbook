"""A3, Chapter 1, fig:ins-lab-curve. An empty graph for the reader, with a faint line: the rule of sRGB for a white field with the value 230."""

from _a3 import GREY, STRUT, page
from _a3_01 import plot, share, value
from chb.figlib import FULL, figure


@figure("a3-01-lab-stripes-curve", size=(FULL, 3.2), kind="graph",
        alt="A graph paper without points. Across: the share of light s from 0 to 1. Up: the value in the file from 0 to 255. A faint dashed line starts at 0, passes "
            "173 at 0.525 and ends at 230 at 1.")
def empty(c):
    page(c, FULL, 3.2)
    x = [k / 10 for k in range(11)]
    f = plot(c, (1.4, 1.35, 12.6, 7.1), (0, 1), (0, 255), x, (0, 50, 100, 150, 200, 250), "share of light $s$", "value in the file", xl=[f"{t:.1f}" for t in x])
    for k in range(1, 20, 2):
        c.segment(tuple(f(k / 20, 0)), tuple(f(k / 20, 255)), color="light", width=0.3, layer=0)
    for v in range(25, 255, 50):
        c.segment(tuple(f(0, v)), tuple(f(1, v)), color="light", width=0.3, layer=0)
    c.path([tuple(f((k / 120) ** 2, value((k / 120) ** 2 * share(230)))) for k in range(121)], color=GREY, width=1.0, dash="dashed")
    p = f(0.72, 197)
    c.text((p[0], p[1] - 0.75), STRUT + "the rule, for white = 230", color="mutedtext")
