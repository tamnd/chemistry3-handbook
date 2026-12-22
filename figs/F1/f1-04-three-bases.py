"""F1, Chapter 4, fig:slo-three-bases. Three powers through the same point, with the slope of each one there."""

import math

from _f1_04 import AIR, OTHER, SLOPE

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BASES = ((2, "2^x", AIR), (math.e, r"\mathrm{e}^x", OTHER), (3, "3^x", SLOPE))
assert [round((b**1e-6 - 1) / 1e-6, 2) for b, _, _ in BASES] == [0.69, 1.0, 1.10]


@figure("f1-04-three-bases", size=(FULL, 2.1), kind="graph",
        alt="Three graphs, of 2 to the x, e to the x and 3 to the x. All three curves go through the height 1 at x equal to 0. The "
            "line that touches the curve there has the slope 0.69, 1.00 and 1.10. A dashed line has the slope 1 in all three. For e "
            "the two lines are the same.")
def three_bases(c):
    for i, (b, name, colour) in enumerate(BASES):
        f = ph.Frame(c, (-1.5, 1.5), (0, 3.2), box=(7.2 * i, 0, 7.2 * i + 5.8, 5.2))
        f.axes("", "", "", "", xticks=(-1, 0, 1), yticks=(0, 1, 2, 3), yticklabels=None if i == 0 else [""] * 4, over=0.2)
        s = math.log(b)
        c.curve(f.fn(lambda x, b=b: b**x, -1.5, min(1.5, math.log(3.2) / s)), color=colour, width=1.7)
        c.segment(f(-0.95, 1 - 0.95 * s), f(1.1, 1 + 1.1 * s), color="ink", width=0.9)
        if b != math.e:
            c.segment(f(-0.95, 0.05), f(1.1, 2.1), color="muted", width=0.9, dash="dashed")
        c.point(f(0, 1), color=colour, r=2.6)
        c.label(f(-1.4, 2.85), name, pos="right", color=colour, gap=0)
        c.text(f(-1.4, 2.25), f"slope {s:.2f}", pos="right", gap=0)
