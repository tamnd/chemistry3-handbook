"""F1, Chapter 5, fig:are-two-counters. Two counters of one current: different heights and the same slopes."""

from _f1_05 import AREA, CURVE, GAP, THIRD, charge, current

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

START = 200.0                                          # C, what the older counter showed at the time zero
AT = 480.0                                             # s, where the slopes are drawn


@figure("f1-05-two-counters", size=(WIDE, 2.8), kind="graph",
        alt="The readings of two counters over 30 minutes. One starts at zero and the other at 200 coulombs. Both curves rise and get "
            "flatter, and the distance between them is 200 coulombs at each time. At eight minutes the lines that touch them are "
            "parallel, with the slope 0.22 coulombs in each second.")
def two_counters(c):
    f = ph.Frame(c, (0, 30), (0, 560), box=(0, 0, 11.6, 6.0))
    f.axes("", "", "", "", xticks=(0, 10, 20, 30), yticks=(0, 100, 200, 300, 400, 500), over=0.3)
    s = current(AT)
    assert round(s, 2) == 0.22 and abs((charge(AT + 0.01) - charge(AT - 0.01)) / 0.02 - s) < 1e-6
    for extra, colour, name in ((0.0, AREA, "set to zero at the start"), (START, THIRD, "running since last week")):
        c.curve([f(t / 60, extra + charge(t)) for t in range(0, 1801, 20)], color=colour, width=1.7)
        q = extra + charge(AT)
        c.segment(f(AT / 60 - 5.5, q - 330 * s), f(AT / 60 + 5.5, q + 330 * s), color=GAP, width=1.0)
        c.point(f(AT / 60, q), color=GAP, r=2.6)
        c.text(f(29.5, extra + charge(1770) - 48), name, pos="left", color=colour, gap=0)
    c.segment(f(15, charge(900)), f(15, START + charge(900)), color=CURVE, width=1.0, dash="dashed")
    c.text(f(15.5, 325), "always 200 C apart", pos="right", color=CURVE, gap=0)
    c.text((0.1, 6.6), "counter (C)", pos="right", gap=0)
    c.text((11.6, -1.25), "time (min)", pos="left", gap=0)
