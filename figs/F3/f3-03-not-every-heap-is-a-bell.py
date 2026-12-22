"""F3, Chapter 3, fig:sca-not-every-heap-is-a-bell. Three exact shapes that break one assumption of the bell each."""

import math

from _f3_03 import MEAN, bars

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


def below(x, m, s):
    return 0.5 * (1 + math.erf((x - m) / (s * math.sqrt(2))))


DIGITS = {k: 0.1 for k in range(10)}
# The wait between clicks is exponential; the bins are a quarter of the mean wait wide.
WAIT = {k / 4: math.exp(-k / 4) - math.exp(-(k + 1) / 4) for k in range(18)}
BOTTLES = {v: 0.5 * sum(below(v + 0.5, m, 1.2) - below(v - 0.5, m, 1.2) for m in (500, 506)) for v in range(495, 512)}
assert abs(sum(BOTTLES.values()) - 1) < 1e-4 and abs(sum(v * p for v, p in BOTTLES.items()) - 503) < 0.02
assert BOTTLES[503] < 0.02 < 0.15 < BOTTLES[500]


@figure("f3-03-not-every-heap-is-a-bell", size=(FULL, 2.2), panels=3, cols=3, aspect="auto", kind="graph",
        alt="Three histograms. The digits 0 to 9 have ten bars of equal height. The waiting times are highest at zero and "
            "fall off to the right with a long tail; the mean lies to the right of the top. The bottles have two hills, "
            "at 500 and at 506 millilitres, and the mean, 503, lies in the valley between them. The means are marked.")
def not_every_heap(cs):
    c = cs[0]
    f = ph.Frame(c, (-0.8, 9.8), (0, 0.2))
    f.axes("", "", xticks=range(10), yticks=[], grid=False, over=(0.1, 0.0))
    bars(f, DIGITS)
    c.path([f(4.5, 0), f(4.5, 0.13)], color=MEAN, width=1.0, dash="dashed")
    c.text(f(4.5, 0.133), "mean", pos="above", gap=0, color=MEAN)
    c.caption = "last digit"
    c = cs[1]
    f = ph.Frame(c, (-0.15, 4.6), (0, 0.26))
    f.axes("", "", xticks=range(5), yticks=[], grid=False, over=(0.05, 0.0))
    bars(f, WAIT, width=0.25, first=0)
    c.path([f(1, 0), f(1, 0.19)], color=MEAN, width=1.0, dash="dashed")
    c.text(f(1.05, 0.19), "mean", pos="right", gap=2, color=MEAN)
    c.caption = "time to the next click"
    c = cs[2]
    f = ph.Frame(c, (495, 511.6), (0, 0.2))
    f.axes("", "", xticks=[497, 500, 503, 506, 509], yticks=[], grid=False, over=(0.2, 0.0))
    bars(f, BOTTLES)
    c.path([f(503, 0), f(503, 0.17)], color=MEAN, width=1.0, dash="dashed")
    c.text(f(503, 0.172), "mean", pos="above", gap=0, color=MEAN)
    c.caption = "volume in mL"
