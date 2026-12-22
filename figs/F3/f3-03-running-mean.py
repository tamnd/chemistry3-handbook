"""F3, Chapter 3, fig:sca-running-mean. The mean of the first N results of the rod, with the band s/sqrt(N)."""

import math

import numpy as np
from _f3_03 import MEAN, READ, RESULTS, SPREAD, M, S, mean, percent, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

RUN = [mean(RESULTS[:n]) for n in range(1, 101)]
assert RUN[0] == 76 and RUN[3] == 70 and RUN[19] == 67.65 and abs(RUN[99] - M) < 1e-9
OUT = [n for n, m in enumerate(RUN, 1) if abs(m - M) > S / math.sqrt(n)]
assert OUT == [1, 2, 3, 4, 5, 6, 9, 74]


@figure("f3-03-running-mean", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="A line starts at 0.076 percent for the first result, falls to 0.070 after four and to 0.0677 after twenty, and "
            "then stays near 0.0678. A band around 0.0678 is wide at the left and gets narrower like one over the root of "
            "the number. The line is above the band at the start and mostly inside it later. Small dots are the single "
            "results, which scatter as much at the end as at the start; the 74th is the lone 0.082.")
def running_mean(c):
    f = ph.Frame(c, (0, 102), (61, 83))
    yt = [62, 66, 70, 74, 78, 82]
    f.axes("N", "", xticks=[1, 20, 40, 60, 80, 100], yticks=yt, yticklabels=[percent(t) for t in yt], grid=False,
           over=(1.5, 0.5))
    ns = np.linspace(1, 100, 200)
    c.polygon([*(f(n, M + S / math.sqrt(n)) for n in ns), *(f(n, M - S / math.sqrt(n)) for n in ns[::-1])],
              fill=tint(SPREAD, 0.72), color=tint(SPREAD, 0.72), width=0.3)
    for n, v in enumerate(RESULTS, 1):
        c.point(f(n, v), color=tint(READ, 0.35), r=1.1)
    c.path([f(n, m) for n, m in enumerate(RUN, 1)], color=MEAN, width=1.6)
    c.text(f(6, 73.6), "mean of the results so far", pos="right", gap=0, color=MEAN)
    c.text(f(1.5, 84.2), "percent", pos="right", gap=0)
