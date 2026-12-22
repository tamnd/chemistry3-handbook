"""P2, Chapter 6, fig:fas-tangent-on-curve. The chord over 12, 6 and 1 minutes about the same moment: it becomes the slope.

The still picture of interactive/tangent-on-curve. The table is run 26 of daniels1921 with the line of its logarithms.
"""

from _p2_06 import K26, LEFT26, MARK, N2O5, T26, left26

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

AT, WIDTHS = 9.0, (12, 6, 1)                           # min
SLOPE = -K26 * left26(AT)                              # mmHg/min


def chord(w):
    return (left26(AT + w / 2) - left26(AT - w / 2)) / w


assert [round(-chord(w), 1) for w in WIDTHS] == [14.1, 13.6, 13.4] and round(-SLOPE, 1) == 13.4


@figure("p2-06-tangent-on-curve", size=(FULL, 2.3), kind="graph",
        alt="Three graphs of the same falling curve, the pressure of N2O5 against time. A straight line goes through "
            "two points of the curve about 9 minutes, 12, 6 and 1 minutes apart. Its slope is minus 14.1, minus 13.6 "
            "and minus 13.4 mmHg per minute, and in the last graph the line only touches the curve.")
def tangent_on_curve(c):
    for i, w in enumerate(WIDTHS):
        f = pl.Frame(c, (0, 20), (0, 300), box=(7.4 * i, 0, 7.4 * i + 6.2, 6.4))
        f.axes("t" if i == 2 else "", "p" if i == 0 else "", "min" if i == 2 else "", "mmHg" if i == 0 else "",
               xticks=(0, 5, 10, 15, 20), yticks=(0, 100, 200, 300), yticklabels=None if i == 0 else [""] * 4, over=0.4)
        c.curve(f.pts([0.25 * j for j in range(5, 81)], [left26(0.25 * j) for j in range(5, 81)]), color=N2O5, width=1.4)
        c.points([f(t, p) for t, p in zip(T26, LEFT26, strict=True) if t <= 20 and p < 300], color=N2O5, r=1.5)
        s, x0 = chord(w), AT - w / 2
        c.segment(*(f(x, left26(x0) + s * (x - x0)) for x in (0.6 if w > 8 else 2, 17.6)), color=MARK, width=1.1)
        for x in (x0, AT + w / 2):
            c.point(f(x, left26(x)), color=MARK, r=2.2)
        c.text(f(19.6, 285), f"{w} min", pos="left", gap=0)
        c.label(f(19.6, 243), f"{s:.1f}", pos="left", color=MARK, gap=0)
    c.text((0, -1.75), "slope of the straight line, in mmHg/min", pos="right", gap=0, color=MARK)
