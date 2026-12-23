"""P4, Chapter 14, fig:osc-s-curve. Slow, then all at once: a product that helps itself beside a decay of the first order."""

import math

from _p4_14 import FORMED, FULL, GREY, frame, helped, page, steepest

from chb.figlib import figure

TM = steepest(0.001)
assert f"{TM:.1f}" == "6.9" and round(helped(TM, 0.001), 2) == 0.5


@figure("p4-14-s-curve", size=(FULL, 2.4), kind="graph",
        alt="Two curves of the part that has reacted against the time. The grey one is steep at the start and gets flatter. The other one stays near "
            "zero for a long time, rises steeply near 6.9 and flattens out at 1: the shape of a long S.")
def curve(c):
    page(c, FULL, 2.4)
    f = frame(c, (0, 14), (0, 1), (1.4, 1.0, 12.4, 5.2))
    f.axes("t", "\\text{part of } \\mathrm{A} \\text{ that has reacted}", "1/(k\\,a_0)", "", xticks=(0, 2, 4, 6, 8, 10, 12, 14), yticks=(0, 0.5, 1), over=0.2)
    f.curve(lambda t: 1 - math.exp(-t / 3), 0, 14, color=GREY)
    f.curve(lambda t: helped(t, 0.001), 0, 14, color=FORMED, width=1.8)
    c.text(f(1.6, 0.62), "first order", pos="center", color=GREY)
    for x, y, w in ((3.0, 0.08, "slow"), (6.0, 0.5, "steep"), (11.6, 0.9, "slow again")):
        c.text(f(x, y), w, pos="center" if w != "steep" else "left", color=FORMED)
    c.point(f(TM, helped(TM, 0.001)), color=FORMED, r=2.6)
    c.segment(f(TM, 0), f(TM, 0.5), color="muted", width=0.7, dash="dashed")
    c.label(f(TM, 0.24), "t = 6.9", pos="right", color="muted")
