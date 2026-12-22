"""F3, Chapter 3, fig:sca-ten-coins. The 1024 ways of ten coins, sorted by the number of heads."""

import math

from _f3_03 import SPREAD, WAYS, bars

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

SD = math.sqrt(sum(w * (k - 5) ** 2 for k, w in enumerate(WAYS)) / 1024)
assert abs(SD - 1.58) < 0.005


@figure("f3-03-ten-coins", size=(WIDE, 2.5), aspect="auto", kind="graph",
        alt="Eleven bars for 0 to 10 heads with the heights 1, 10, 45, 120, 210, 252, 210, 120, 45, 10 and 1. The bars "
            "for 4, 5 and 6 heads are dark. Two arrows from the middle show one standard deviation, 1.58 heads.")
def ten_coins(c):
    f = ph.Frame(c, (-0.7, 10.7), (0, 300))
    f.axes("", "", xticks=range(11), yticks=[0, 100, 200], grid=False, over=(0.12, 4))
    bars(f, dict(enumerate(WAYS)), k=0.82)
    bars(f, {k: WAYS[k] for k in (4, 5, 6)}, k=0.35)
    for k, n in enumerate(WAYS):
        c.text(f(k, n), str(n), pos="above", gap=2)
    y = 288
    c.segment(f(5, 276), f(5, 300), color=SPREAD, width=0.8)
    for sign in (-1, 1):
        c.arrow(f(5, y), f(5 + sign * SD, y), color=SPREAD, width=1.0)
    c.label(f(5 + SD + 0.1, y), "s = 1.58", pos="right", color=SPREAD, gap=1)
    c.text(f(-0.6, 300), "ways", pos="right", gap=0)
    c.text(f(10.6, -52), "number of heads", pos="left", gap=0)
