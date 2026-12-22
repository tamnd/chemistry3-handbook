"""F3, Chapter 3, fig:sca-summary-map. The crowd of the readings, the crowd of the mean, and a push that shows in neither."""

import numpy as np
from _f3_03 import COUNTS, MEAN, READ, SPREAD, M, S, bars, bell, percent

from chb.figlib import FULL, figure, tint
from chb.figlib import physics as ph

PUSH = 5.0          # a made-up push, in thousandths of one percent, larger than any that this rod can have
assert abs(S / 10 - 0.30) < 0.005


@figure("f3-03-summary-map", size=(FULL, 2.5), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three panels with the same scale. Left, the histogram of 99 of the 100 results (the lone 0.082 is off the scale) with its mean at 0.0678 percent and a "
            "bar s of 0.0030 percent. Middle, a narrow curve at the same mean with the width 0.0003 percent. Right, the "
            "pale histogram and the narrow curve stand together, a dashed line with a question mark stands to the left "
            "of them, and an arrow b leads from it to the curve.")
def summary_map(cs):
    for i, c in enumerate(cs):
        f = ph.Frame(c, (58, 80), (0, 19))
        ticks = [60, 68, 76]
        f.axes("", "", xticks=ticks, xticklabels=[percent(t) for t in ticks], yticks=[], grid=False, over=(0.5, 0.0),
               yat=None)
        if i != 1:
            bars(f, {k: n for k, n in COUNTS.items() if k < 80}, k=0.6 if i == 0 else 0.85)
        if i:
            xs = np.linspace(M - 4 * S / 10, M + 4 * S / 10, 80)
            c.polygon([f(x, 11.4 * bell(x, M, S / 10)) for x in xs], fill=tint(MEAN, 0.5), color=MEAN, width=0.7)
        if i == 0:
            c.path([f(M, 0), f(M, 17)], color=MEAN, width=0.9, dash="dashed")
            c.segment(f(M, 17), f(M + S, 17), color=SPREAD, width=2.0)
            c.label(f(M + S, 17), "s", pos="right", gap=3, color=SPREAD)
            c.caption = "one reading"
        elif i == 1:
            c.segment(f(M, 17), f(M + S / 10, 17), color=SPREAD, width=2.0)
            c.label(f(M + S / 10, 17), r"s/\sqrt{N}", pos="right", gap=3, color=SPREAD)
            c.caption = "the mean of 100"
        else:
            c.path([f(M - PUSH, 0), f(M - PUSH, 17)], color="ink", width=0.9, dash="dashed")
            c.text(f(M - PUSH, 17), "truth?", pos="above", gap=2)
            c.arrow(f(M - PUSH, 17), f(M, 17), color="ink", width=1.0)
            c.label(f(M, 17), "b", pos="right", gap=3)
            c.caption = "a shared push"
    assert READ
