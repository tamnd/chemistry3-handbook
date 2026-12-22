"""F3, Chapter 3, fig:sca-two-brands. Two brands of a tablet with the same mean and another scatter."""

from _f3_03 import MEAN, READ, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A = [495, 497, 498, 499, 500, 500, 501, 502, 503, 505]          # made up, in mg
B = [300, 700] * 5
assert mean(A) == mean(B) == 500


@figure("f3-03-two-brands", size=(WIDE, 1.9), aspect="auto", kind="graph",
        alt="Two rows over one axis from 250 to 750 milligrams. In the row of brand A the ten dots stand in one narrow heap "
            "at 500. In the row of brand B five dots stand at 300 and five at 700. The dashed line of the mean is at 500 for "
            "both.")
def two_brands(c):
    f = ph.Frame(c, (240, 760), (0, 6.6))
    f.axes("", "", over=(0, 0), xticks=[300, 400, 500, 600, 700], yticks=[], grid=False, yat=None)
    c.text(f(500, -1.75), "active substance in one tablet, mg", pos="center")
    c.path([f(500, 0), f(500, 6.4)], color=MEAN, width=1.0, dash="dashed")
    c.text(f(512, 1.3), "mean of both", pos="right", gap=0, color=MEAN)
    for y, name, v in ((2.6, "brand A", A), (0.35, "brand B", B)):
        c.text(f(232, y + 0.5), name, pos="left", gap=0)
        seen = {}
        for x in v:
            step = 12 * round(x / 12) if name == "brand A" else x
            k = seen[step] = seen.get(step, -1) + 1
            c.point(f(x, y + 0.34 * k), color=READ, r=2.0)
