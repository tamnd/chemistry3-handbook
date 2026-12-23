"""P4, Chapter 13, fig:jum-data-lab-water. The five records of the lab on paper."""

from _p4_13 import BACK, FORMED, FORWARD, FULL, HIDDEN, USED, frame, page

from chb.figlib import figure

T = (2, 4, 8, 12, 16, 24)
RECORDS = ((95, 88, 79, 71, 61, 49), (91, 86, 73, 61, 53, 39), (89, 80, 61, 49, 39, 23), (81, 68, 45, 30, 21, 9), (71, 48, 24, 12, 5, 1))


@figure("p4-13-data-lab-water", size=(FULL, 2.8), kind="graph",
        alt="Five rows of open points against time up to 24 microseconds. All begin near 100 percent. The row of mixture 1 is still at 49 percent at the end, and the row of mixture 5 is at 1 percent.")
def records(c):
    page(c, FULL, 2.8)
    f = frame(c, (0, 24), (0, 100), (1.2, 1.05, 11.4, 6.05))
    f.axes("t", "\\mathrm{left\\ of\\ the\\ push}", "µs", "\\%", xticks=(0, 4, 8, 12, 16, 20, 24), yticks=(0, 25, 50, 75, 100), over=0.3)
    for i, (row, colour) in enumerate(zip(RECORDS, (USED, FORWARD, HIDDEN, FORMED, BACK), strict=True)):
        c.path([tuple(f(t, y)) for t, y in zip(T, row, strict=True)], color=colour, width=0.8, dash="dashed")
        for t, y in zip(T, row, strict=True):
            c.point(f(t, y), color=colour, hollow=True, r=2.0)
        c.text(f(24, row[-1] + {3: 4, 4: 3}.get(i, 0)), str(i + 1), pos="right", gap=6, color=colour)
    c.text((11.75, 4.6), "mixture", pos="center", color="muted")
