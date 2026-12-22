"""F2, Chapter 1, fig:rsk-heat-out. The volume and the surface of a lump that grows from 1 to 100 times."""

import math

from _f2_01 import HOT, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

log = math.log10
SURFACE = 100 ** (2 / 3)
assert round(SURFACE, 1) == 21.5 and round(SURFACE / 100, 2) == 0.22


@figure("f2-01-heat-out-heat-in", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="A graph with two axes in steps of ten. Across: how many times as much substance, from 1 to 100. Two straight lines begin together at 1. The line of the heat "
            "inside reaches 100, the line of the surface reaches 21.5.")
def heat_out(c):
    f = ph.Frame(c, (0, 2), (0, 2))
    ticks = [1, 2, 5, 10, 20, 50, 100]
    names = [str(t) for t in ticks]
    f.axes("", "", xticks=[log(t) for t in ticks], xticklabels=names, yticks=[log(t) for t in ticks], yticklabels=names, over=(0.06, 0.08))
    c.text(f(0.0, 2.14), "how many times as large", pos="right", gap=2, size="footnotesize")
    c.text(f(1.0, -0.3), "how many times as much substance", pos="center", gap=0, size="footnotesize")
    c.path([f(0, 0), f(2, 2)], color=HOT, width=1.7)
    c.path([f(0, 0), f(2, log(SURFACE))], color=WATER, width=1.7)
    c.path([f(2, log(SURFACE) + 0.03), f(2, 1.97)], width=0.9, arrow="<->")
    c.text(f(1.18, 1.2), "heat inside", pos="above left", color=HOT, gap=2)
    c.text(f(1.35, 0.9), "surface, the way out", pos="below right", color=WATER, gap=1)
    c.text(f(2, 1.66), "4.6 times", pos="right", gap=4, size="footnotesize")
