"""F3, Chapter 5, fig:bud-problem-ten-in-order. Ten results in the order of the work. The numbers are made up."""

from statistics import mean

from _f3_05 import READ, SPREAD

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

TEN = (10.02, 10.05, 10.11, 10.10, 10.17, 10.21, 10.20, 10.28, 10.31, 10.35)


@figure("f3-05-problem-ten-in-order", size=(WIDE, 2.1), aspect="auto", kind="graph",
        alt="Ten points against their number, from 10.02 to 10.35 millimoles in a litre, that rise nearly all the time. At the side a bar of 0.05 on "
            "each side of the mean.")
def problem_ten_in_order(c):
    f = ph.Frame(c, (0, 11.6), (9.95, 10.42))
    f.axes("", "", xticks=(2, 4, 6, 8, 10), yticks=(10.0, 10.1, 10.2, 10.3, 10.4),
           yticklabels=["10.0", "10.1", "10.2", "10.3", "10.4"], over=(0, 0))
    c.text(f(5.5, 9.84), "number of the analysis")
    c.text(f(0, 10.45), "result, in mmol/L", pos="right", gap=0)
    for i, v in enumerate(TEN, 1):
        c.point(f(i, v), color=READ, r=3.0)
    m, u = mean(TEN), 0.005 * mean(TEN)
    c.segment(f(11.1, m - u), f(11.1, m + u), color=SPREAD, width=1.8)
    for s in (-1, 1):
        c.segment(f(10.98, m + s * u), f(11.22, m + s * u), color=SPREAD, width=1.8)
