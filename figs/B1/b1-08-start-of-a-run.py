"""B1, Chapter 8, fig:mmk-start. The run with 41.6 mmol/L, a line to its first sample and a line to a later one."""

from _b1 import page
from _b1_03 import graph
from _b1_08 import RUN, dot, plain, samples, say
from chb.figlib import FULL, figure


@figure("b1-08-start-of-a-run", size=(FULL, 2.9), kind="graph",
        alt="Split sugar against time for one run with seven samples that bend over below 41.6 millimoles per litre. A steep line goes from zero through the first sample, and a flatter "
            "dashed line from zero to the sample at 91 minutes.")
def draw(c):
    page(c, FULL, 2.9)
    at = graph(c, 1.3, 1.35, 11.4, 5.15, (0, 160), (0, 48), range(0, 161, 20), range(0, 41, 10), "time in minutes", "sugar split, in mmol/L", fx=plain, fy=plain)
    run = [(t, s * x) for s, t, x in samples() if s == 41.6]
    assert len(run) == 7
    c.segment(at(0, 41.6), at(160, 41.6), color="muted", width=0.9, dash="dotted")
    say(c, at(45, 41.6), "all the sugar, 41.6 mmol/L", 90, "mutedtext", gap=1)
    (t1, y1), (t2, y2) = run[0], run[3]
    assert y1 / t1 > y2 / t2
    c.segment(at(0, 0), at(62, 62 * y1 / t1), width=1.3)
    c.segment(at(0, 0), at(t2, y2), width=1.2, dash="dashed")
    for p in run:
        dot(c, at(*p), RUN[41.6], 0.12)
    say(c, at(56, 56 * y1 / t1), f"{y1 / t1:.2f} mmol/(L min)", 170, gap=5)
    say(c, at(64, 64 * y2 / t2), f"{y2 / t2:.2f} mmol/(L min)", -40, gap=6)
