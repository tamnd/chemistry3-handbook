"""P4, Chapter 2, fig:fad-problem-high-start. The enzyme with r_max = 4 units per hour and K_M = 4 units, from 40, 20 and 2."""

from _p4_02 import BACK, HIDDEN, USED, WIDE, busy, busy_curve, frame, page

from chb.figlib import figure

ROWS = ((40, BACK), (20, HIDDEN), (2, USED))
assert [round(busy(v / 2, v, 4, 4), 1) for v, _ in ROWS] == [5.7, 3.2, 0.9]


@figure("p4-02-problem-high-start", size=(WIDE, 2.3), kind="graph",
        alt="The amount of the substance against hours from three starts. From 40 units it falls almost on a straight line for nine hours and then bends. From 20 "
            "units it does the same earlier. From 2 units it only bends. A mark stands on each curve where half of its start is left.")
def starts(c):
    page(c, WIDE, 2.3)
    f = frame(c, (0, 16), (0, 40), (1.1, 0.9, 9.3, 5.1))
    f.axes("t", "\\text{units}", "h", xticks=(0, 4, 8, 12, 16), yticks=(0, 10, 20, 30, 40), over=0.2)
    for v, col in ROWS:
        c.path([f(*p) for p in busy_curve(v, 4, 4, 16)], color=col, width=1.6)
        c.point(f(busy(v / 2, v, 4, 4), v / 2), color=col, r=2.4)
