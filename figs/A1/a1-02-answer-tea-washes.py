"""A1, Chapter 2, fig:sep-tea-answer. The colour that is left in the leaves after n cups, on a scale of equal factors."""

from _a1_02 import ANALYTE, STRUT, WRONG, page

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

H = 2.5
F = 0.38
LEFT = [100 * F ** n for n in range(6)]
assert [round(v, 1) for v in LEFT] == [100.0, 38.0, 14.4, 5.5, 2.1, 0.8] and LEFT[4] > 1 > LEFT[5]


@figure("a1-02-answer-tea-washes", size=(FULL, H), aspect="auto", kind="graph",
        alt="Colour left in the leaves, in milligrams on a scale of tens, against the number of cups. The points 100, 38, 14, 5.5, 2.1 and 0.8 lie on a straight line that falls. After the fifth cup "
            "the point is under the dashed line at 1 milligram for the first time.")
def tea(c):
    import math
    page(c, FULL, H)
    f = ph.Frame(c, (-0.3, 5.7), (-0.75, 2.35), box=(1.7, 1.1, 12.4, 5.6))
    f.axes("", "", "", "", xticks=range(6), yticks=(0, 1, 2), yticklabels=("1", "10", "100"), grid=True)
    c.text((1.85, 6.0), STRUT + "colour left in the leaves, mg", pos="right", color="mutedtext")
    c.text((7.05, 0.3), STRUT + "cups so far", color="mutedtext")
    c.segment(f(-0.3, 0), f(5.7, 0), color=WRONG, width=1.2, dash="dashed")
    c.segment(f(0, 2), f(5.6, 2 + 5.6 * math.log10(F)), color=ANALYTE, width=1.2)
    for n, v in enumerate(LEFT):
        p = f(n, math.log10(v))
        c.circle(p, 0.12, n=24, fill=ANALYTE, color="white", width=0.8)
        side, up = (-0.12, -0.28) if v < 1 else (0.12, 0.3)
        c.text((p[0] + side, p[1] + up), STRUT + ("100", "38", "14", "5.5", "2.1", "0.8")[n], pos="left" if v < 1 else "right", color=ANALYTE)
