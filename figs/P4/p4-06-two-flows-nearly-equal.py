"""P4, Chapter 6, fig:nev-two-flows. The flow into B, the flow out of B and the rest, for the ratio 10."""

from _p4_06 import FORMED, FULL, HIDDEN, USED, course, frame, page, tint, FILL

from chb.figlib import figure

R = 10
into = lambda t: course(1, 0, R, t)[0]                 # noqa: E731
out = lambda t: R * course(1, 0, R, t)[1]              # noqa: E731
assert abs(into(0.256) - out(0.256)) < 0.002
assert 0.08 < (out(0.55) - into(0.55)) / into(0.55) < 0.12


@figure("p4-06-two-flows-nearly-equal", size=(FULL, 2.7), kind="graph",
        alt="Flows in parts of the start per hour against the time from 0 to 3 hours. The flow into B falls from 1. The flow out of B rises from "
            "zero, meets the first at 0.26 hours and then runs a little above it. The rest starts at 1, passes zero at 0.26 hours and stays "
            "slightly below zero.")
def flows(c):
    page(c, FULL, 2.7)
    f = frame(c, (0, 3), (-0.2, 1.0), (1.0, 0.7, 12.4, 6.0))
    f.axes("t", "\\text{flow}", "h", "1/\\text{h}", xticks=(0, 1, 2, 3), xticklabels=["", "1", "2", "3"], yticks=(0, 0.5, 1), yticklabels=["0", "0.5", "1"], xat=0, over=0.3)
    ts = [3 * i / 200 for i in range(201)]
    c.path([f(t, 0) for t in ts] + [f(t, into(t) - out(t)) for t in reversed(ts)], closed=True, color=None, fill=tint(HIDDEN, 0.8), layer=FILL)
    f.curve(into, 0, 3, color=USED)
    f.curve(out, 0, 3, color=FORMED)
    f.curve(lambda t: into(t) - out(t), 0, 3, color=HIDDEN, width=0.9, dash="dashed")
    c.point(f(0.256, into(0.256)), r=2.3)
    c.text(f(0.12, into(0.12)), "into B", pos="above right", gap=3, color=USED)
    c.text(f(1.0, out(1.0)), "out of B", pos="above right", gap=3, color=FORMED)
    c.text(f(0.85, into(0.85) - out(0.85)), "the rest: into B minus out of B", pos="below right", gap=9, color=HIDDEN)
