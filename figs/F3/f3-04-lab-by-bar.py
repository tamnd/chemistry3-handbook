"""F3, Chapter 4, fig:tru-lab-by-bar. The mean difference of the two rounds in each of the five bars."""

from _f3_04 import BAR, DIFFERENCES, MEAN, READ, SPREAD, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

BARS = sorted(set(BAR))
assert BARS == [1, 5, 20, 50, 85]
GROUPS = [[d for b, d in zip(BAR, DIFFERENCES, strict=True) if b == k] for k in BARS]
AT = [mean(g) for g in GROUPS]
assert [round(v, 1) for v in AT] == [3.1, 3.3, 0.0, 2.5, 2.1] and all(len(g) == 10 for g in GROUPS)
HALF = deviation(DIFFERENCES) / 10 ** 0.5
assert round(HALF, 1) == 1.2 and round(deviation(AT), 1) == 1.3


@figure("f3-04-lab-by-bar", size=(WIDE, 2.2), aspect="auto", kind="graph",
        alt="Five columns, one for each bar of the rod, with ten small dots each and a larger dot with a bar for their mean. The "
            "means are 3.1, 3.3, 0.0, 2.5 and 2.1. A dashed line marks the mean of all, 2.2. The small dots spread from "
            "minus 10 to 10.")
def lab_by_bar(c):
    low, high = min(DIFFERENCES), max(DIFFERENCES)
    f = ph.Frame(c, (0.4, 5.6), (low - 1.5, high + 1.5))
    f.axes("", "", over=(0, 0), xticks=range(1, 6), xticklabels=[str(b) for b in BARS], yticks=[-10, -5, 0, 5, 10])
    c.text(f(3, low - 5.2), "number of the bar", pos="center")
    c.text(f(0.4, high + 2.8), "first minus second, in 0.001 percent", pos="right", gap=0)
    c.segment(f(0.4, 0), f(5.6, 0), color="ink", width=0.7)
    c.path([f(0.4, 2.2), f(5.6, 2.2)], color=MEAN, width=1.0, dash="dashed")
    c.text(f(5.65, 2.2), "mean 2.2", pos="right", gap=0, color=MEAN)
    for i, (g, v) in enumerate(zip(GROUPS, AT, strict=True), 1):
        for j, d in enumerate(sorted(g)):
            c.point(f(i - 0.2 + 0.09 * sorted(g)[:j].count(d), d), color="muted", r=1.4)
        c.segment(f(i + 0.25, v - HALF), f(i + 0.25, v + HALF), color=SPREAD, width=1.3)
        c.point(f(i + 0.25, v), color=READ, r=3.0)
