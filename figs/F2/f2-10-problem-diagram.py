"""F2, Chapter 10, fig:mel-problem-diagram. Two invented solids A and B in all proportions, by the simplest law."""

from _f2_10 import MELT, ZERO, ends_at, lowest, tint

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

A, B = (110 + ZERO, 20000.0), (130 + ZERO, 26000.0)
SHARE, LOW = lowest(A, B)
assert round(100 * SHARE) == 37 and round(LOW, 1) == 83.9 and round(ends_at(A, 0.2)) == 97 and round(ends_at(B, 0.4)) == 105


@figure("f2-10-problem-diagram", size=(WIDE, 2.9), aspect="auto", kind="graph",
        alt="A diagram of temperature against the percentage of B. One line falls from 110 degrees Celsius at pure A, the other one from 130 degrees at pure B. They meet at 37 percent of "
            "B and 84 degrees. A dashed line runs through the meeting point.")
def diagram(c):
    f = ph.Frame(c, (0, 100), (75, 135))
    xs = [100 * i / 200 for i in range(201)]
    top = [max(ends_at(A, min(x / 100, 0.9)), ends_at(B, min(1 - x / 100, 0.9))) for x in xs]
    c.path([tuple(f(0, LOW)), *[tuple(f(x, y)) for x, y in zip(xs, top, strict=True)], tuple(f(100, LOW))], closed=True, fill=tint(MELT, 0.86), color=None)
    f.axes(r"\text{B / \%}", r"\text{temperature / °C}", xticks=list(range(0, 101, 10)), yticks=[80, 90, 100, 110, 120, 130], over=(3, 3))
    f.curve(lambda _: LOW, 0, 100, color=MELT, width=1.2, dash="dashed")
    f.curve((xs, top), color=MELT, width=1.9)
