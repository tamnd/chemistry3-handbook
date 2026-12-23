"""P4, Chapter 3, fig:hon-problem-two-laws. Order one and order two through the first four points of run 26."""

from _p4_03 import C26, FORMED, FORWARD, T26, WIDE, dots, frame, law, page

from chb.figlib import figure

ONE, TWO = law(1, T26[:4], C26[:4]), law(2, T26[:4], C26[:4])
assert [round(a.f(12)) for a in (ONE, TWO)] == [113, 134] and f"{ONE.f(38):.1f} {TWO.f(38):.1f}" == "10.4 55.7"


@figure("p4-03-problem-two-laws", size=(WIDE, 2.4), kind="graph",
        alt="Four dots between 3 and 6 minutes and two curves through them. They part later: order two stays above order one, and at 38 minutes the two are "
            "at 56 and 10 mmHg.")
def two(c):
    page(c, WIDE, 2.4)
    f = frame(c, (0, 40), (0, 360), (1.15, 0.95, 9.1, 5.3))
    f.axes("t", "c", "min", "mmHg", xticks=(0, 10, 20, 30, 40), yticks=(0, 100, 200, 300), over=0.2)
    f.curve(TWO.f, 0.9, 39.5, color=FORMED)
    f.curve(ONE.f, 0, 39.5, color=FORWARD)
    dots(c, f, T26[:4], C26[:4], r=2.0)
    c.text(f(21, 135), "order two", pos="center", color=FORMED)
    c.text(f(13, 45), "order one", pos="center", color=FORWARD)
