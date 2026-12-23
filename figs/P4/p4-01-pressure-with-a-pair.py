"""P4, Chapter 1, fig:rat-pressure-with-a-pair. Run 26: the promised pressure, and the pressure that the gauge showed."""

import math

from _p4_01 import FORWARD, FULL, HIDDEN, K26, P26, START, T26, dots, frame, page, tint, total

from chb.figlib import figure

promise = lambda t: START + 1.5 * START * (1 - math.exp(-K26 * t))             # noqa: E731
real = lambda t: total(START * (1 - math.exp(-K26 * t)))                       # noqa: E731
HALF = math.log(2) / K26
assert round(START * 1.75) == 580 and abs(real(HALF) - 522) < 3


@figure("p4-01-pressure-with-a-pair", size=(FULL, 2.5), kind="graph",
        alt="Total pressure against time for run 26. The dashed upper curve goes from 331 to 812 mmHg in 38 minutes. The dots of the "
            "paper lie on a lower curve that reaches 664. The gap between the two is shaded and grows. At 7.7 minutes, when half of "
            "the N2O5 is gone, the upper curve is at 580 and the lower one at 522.")
def gap(c):
    page(c, FULL, 2.5)
    f = frame(c, (0, 40), (300, 850), (1.0, 0.8, 11.4, 5.6))
    f.axes("t", "P", "min", "mmHg", xticks=range(0, 41, 10), yticks=range(300, 801, 100), over=0.3)
    ts = [0.25 * i for i in range(161)]
    up, low = f.pts(ts, [promise(t) for t in ts]), f.pts(ts, [real(t) for t in ts])
    c.region([*up, *low[::-1]], color=HIDDEN, k=0.86)
    c.path(up, color=FORWARD, width=1.2, dash="dashed")
    c.path(low, color=HIDDEN, width=1.0)
    dots(c, f, T26, P26, color="ink", r=1.8)
    c.text(f(16, promise(16)), "promised: all single", pos="above left", gap=3, color=FORWARD)
    c.text(f(27, real(27)), "the gauge", pos="below right", gap=5)
    c.text(f(31, 720), "the pairs", pos="center", color=HIDDEN)
    c.helper(f(HALF, 300), f(HALF, 580))
    for y in (580, real(HALF)):
        c.point(f(HALF, y), color="ink", hollow=True, r=2.6)
    c.label(f(HALF, 580), "580", pos="above left", gap=3, tick=True)
    c.label(f(HALF, real(HALF)), "522", pos="below right", gap=4, tick=True)
    c.text(f(HALF, 330), "half is gone", pos="right", gap=4, color="muted")
