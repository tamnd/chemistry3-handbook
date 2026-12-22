"""F2, Chapter 7, fig:cry-mass-against-time. The mass of a plate of wet salt from day to day, with invented numbers."""

from _f2_07 import GOOD, PUSH, WATER

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

DAYS = [0, 0.5, 1, 1.5, 2, 2.5, 3]
MASS = [14.00, 11.35, 10.21, 9.82, 9.67, 9.62, 9.61]
LIMIT = 0.02
assert MASS[-2] - MASS[-1] < LIMIT + 1e-9 < MASS[-3] - MASS[-2] and MASS[2] - MASS[-1] > 0.5


@figure("f2-07-mass-against-time", size=(WIDE, 2.6), kind="graph",
        alt="Mass in grams against days of drying. Seven points fall from 14.0 grams at the start to 10.21 after one day and flatten out to 9.62 and 9.61 grams after two and a half and three days.")
def dries(c):
    c.view(-1.3, 13.2, -1.35, 7.6)
    f = ph.Frame(c, (0, 3), (9, 14), box=(0, 0, 12.0, 6.5))
    f.axes("", "", xticks=(0, 1, 2, 3), yticks=range(9, 15), grid=True, over=(0.3, 0.3))
    c.segment(f(0, 9.61), f(3, 9.61), color=GOOD, width=0.9, dash="dashed")
    c.path([f(t, m) for t, m in zip(DAYS, MASS, strict=True)], color=WATER, width=1.0, dash="dashed")
    for t, m in zip(DAYS, MASS, strict=True):
        c.circle(f(t, m), 0.15, fill=WATER, color=None)
    c.text(f(0, 14), "14.00", pos="right", gap=5, size="small")
    c.text(f(1, 10.21), "10.21, looks dry", pos="above right", gap=4, color=PUSH)
    c.text(f(2.5, 9.62), "9.62", pos="above", gap=5, size="small")
    c.text(f(3, 9.61), "9.61", pos="above", gap=5, size="small")
    c.text((0.15, 7.1), "g on the scale (invented)", pos="right", gap=0, size="small")
    c.text((12.0, -1.05), "days", pos="left", gap=0, size="small")
