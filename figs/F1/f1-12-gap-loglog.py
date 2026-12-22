"""F1, Chapter 12, fig:apx-gap-loglog. The gap on two logarithmic axes: two steps up for one step to the right."""

import math

from _f1_12 import MORE, SHORT, bound, gap

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph


def lg(x):
    return math.log10(x)


@figure("f1-12-gap-loglog", size=(WIDE, 3.0), kind="graph",
        alt="The gap against the time, both with powers of ten on the axes. From 1 day to 100 days the gap climbs along a straight line from about 0.00001 "
            "to 0.1, two steps up for one step to the right. The dashed bound lies on it and passes a little above it at the right end.")
def gap_loglog(c):
    f = ph.Frame(c, (-0.05, 2.45), (-5.1, 0.35), box=(0, 0, 12.0, 10.2))
    f.axes("", "", "", "", xticks=(0, 1, 2), xticklabels=("1", "10", "100"), yticks=(-5, -4, -3, -2, -1, 0),
           yticklabels=("0.00001", "0.0001", "0.001", "0.01", "0.1", "1"), over=0.25)
    c.text((12.4, 0), "days", pos="right", gap=0)
    c.text((0.3, 10.8), "gap", pos="right", gap=0)
    c.curve([f(0.024 * i, lg(gap(10 ** (0.024 * i)))) for i in range(101)], color=MORE, width=1.9)
    c.curve([f(0.024 * i, lg(bound(10 ** (0.024 * i)))) for i in range(101)], color="ink", width=1.0, dash="dashed")
    c.points([f(lg(t), lg(gap(t))) for t in (1, 10, 100)], color=MORE, r=2.8)
    assert [round(gap(t), n) for t, n in ((1, 6), (10, 4), (100, 2))] == [0.000013, 0.0012, 0.11]
    a, b = f(1, lg(gap(10))), f(2, lg(gap(10)))
    c.path([a, b, f(2, lg(gap(100)))], color=SHORT, width=0.9)
    c.text(((a[0] + b[0]) / 2, a[1]), "ten times", pos="below", gap=4, color=SHORT)
    c.text(f(2, -1.95), "nearly a", pos="right", gap=5, color=SHORT)
    c.text(f(2, -2.4), "hundred", pos="right", gap=5, color=SHORT)
    c.text(f(2, -2.85), "times", pos="right", gap=5, color=SHORT)
