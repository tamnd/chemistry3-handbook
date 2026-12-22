"""F3, Chapter 3, fig:sca-ten-groups-of-three. The first ten groups of three results of the rod, each with its s."""

from _f3_03 import READ, RESULTS, SPREAD, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

GROUPS = [RESULTS[3 * i:3 * i + 3] for i in range(10)]
DEV = [deviation(g) for g in GROUPS]
assert [round(d, 1) for d in DEV] == [4.5, 2.6, 2.6, 1.2, 2.3, 2.1, 0.6, 4.5, 2.5, 0.6]


@figure("f3-03-ten-groups-of-three", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Ten columns, one for each group. Each has three dots, the results, and a bar of the length of s to each side of "
            "their mean. The bars of groups 1 and 8 are long, with s of 4.5 thousandths of one percent, and those of groups 7 and 10 "
            "are short, with 0.6.")
def ten_groups_of_three(c):
    f = ph.Frame(c, (0.4, 10.6), (60.5, 77.5))
    ticks = [62, 66, 70, 74]
    f.axes("", "", over=(0, 0), xticks=range(1, 11), yticks=ticks, yticklabels=[f"0.0{t}" for t in ticks])
    c.text(f(0.4, 78.8), "magnesium, percent", pos="right", gap=0)
    c.text(f(5.5, 57.0), "group", pos="center")
    for i, (g, d) in enumerate(zip(GROUPS, DEV, strict=True), 1):
        m = mean(g)
        c.segment(f(i - 0.22, m - d), f(i - 0.22, m + d), color=SPREAD, width=1.6)
        for y in (m - d, m + d):
            c.segment(f(i - 0.32, y), f(i - 0.12, y), color=SPREAD, width=1.2)
        for k, v in enumerate(sorted(g)):
            same = sorted(g)[:k].count(v)
            c.point(f(i + 0.08 + 0.2 * same, v), color=READ, r=2.3)
