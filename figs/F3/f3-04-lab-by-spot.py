"""F3, Chapter 4, fig:tru-lab-by-spot. The mean difference of the two rounds at each of the ten spots."""

from _f3_04 import DIFFERENCES, MEAN, READ, SPREAD, deviation, mean

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

AT = [mean(DIFFERENCES[k::10]) for k in range(10)]
assert [round(v, 1) for v in AT] == [5.2, 4.6, 3.2, 3.2, 1.8, 2.8, -0.8, 1.4, 1.2, -0.6]
HALF = deviation(DIFFERENCES) / 5 ** 0.5
assert abs(HALF - 1.63) < 0.005


@figure("f3-04-lab-by-spot", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="Ten points with bars against the number of the spot. Spots 1 to 4 lie between 5.2 and 3.2, spots 5 and 6 at 1.8 "
            "and 2.8, and spots 7 to 10 at minus 0.8, 1.4, 1.2 and minus 0.6. A dashed line marks the mean of all, 2.2.")
def lab_by_spot(c):
    f = ph.Frame(c, (0.4, 10.6), (-3, 7.5))
    f.axes("", "", over=(0, 0), xticks=range(1, 11), yticks=[-2, 0, 2, 4, 6])
    c.text(f(5.5, -5.1), "number of the spot", pos="center")
    c.text(f(0.4, 8.3), "first minus second, in 0.001 percent", pos="right", gap=0)
    c.segment(f(0.4, 0), f(10.6, 0), color="ink", width=0.7)
    c.path([f(0.4, 2.2), f(10.6, 2.2)], color=MEAN, width=1.0, dash="dashed")
    c.text(f(10.7, 2.2), "mean 2.2", pos="right", gap=0, color=MEAN)
    for k, v in enumerate(AT):
        c.segment(f(k + 1, v - HALF), f(k + 1, v + HALF), color=SPREAD, width=1.1)
        c.point(f(k + 1, v), color=READ, r=2.8)
