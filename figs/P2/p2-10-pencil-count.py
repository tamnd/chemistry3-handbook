"""P2, Chapter 10, fig:sto-pencil-count. Ten ions leave in each minute, one tenth of those in the water comes back."""

from _p2_10 import MARK

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

IN, BACKWARD = [0.0], [0.0]
for _ in range(50):
    BACKWARD.append(IN[-1] / 10)
    IN.append(IN[-1] + 10 - BACKWARD[-1])
assert [round(IN[k], 1) for k in (1, 2, 3, 4, 10, 30, 50)] == [10, 19, 27.1, 34.4, 65.1, 95.8, 99.5]
assert [round(BACKWARD[k], 1) for k in (3, 4, 10, 30, 50)] == [1.9, 2.7, 6.1, 9.5, 9.9]
assert abs(IN[50] - 100 * (1 - 0.9 ** 50)) < 1e-9


@figure("p2-10-pencil-count", size=(FULL, 2.4), kind="graph",
        alt="Two graphs against the time in minutes, from 0 to 50. Left: the ions in the water rise from 0, fast at first, "
            "and come near to a dashed line at 100. Right: the ions that leave are a flat line at 10 in a minute; those "
            "that come back rise from 0 to nearly 10.")
def pencil_count(c):
    f = pl.Frame(c, (0, 50), (0, 120), box=(0, 0, 9.4, 5.4))
    f.axes("\\text{time}", "\\text{ions in the water}", xunit="\\text{min}", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 50, 100])
    c.segment(f(0, 100), f(50, 100), color="muted", width=0.8, dash="dashed")
    for k, n in enumerate(IN):
        c.circle(f(k, n), 0.1, color=None, fill=MARK)
    g = pl.Frame(c, (0, 50), (0, 12), box=(15.2, 0, 24.6, 5.4))
    g.axes("\\text{time}", "\\text{ions in each minute}", xunit="\\text{min}", xticks=[0, 10, 20, 30, 40, 50], yticks=[0, 5, 10])
    c.segment(g(0, 10), g(50, 10), color="ink", width=1.4)
    for k in range(1, 51):
        c.circle(g(k, BACKWARD[k]), 0.1, color=None, fill=MARK)
    c.text(g(38, 11), "leave", pos="right", gap=0)
    c.text(g(14, 6.2), "come back", pos="right", gap=0, color=MARK)
