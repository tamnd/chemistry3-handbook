"""F1, Chapter 7, fig:req-lab-parabola. The data lab of 1905: the line of the slow half-life, and the sum of squares for each fast one."""

import math
import os

from _f1_07 import B, C, FIELD, middle, top
from _f1_07_rod import READINGS, ROOT

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

_run = ph.read_table(os.path.join(ROOT, "data", "F1", "rutherford-1905", "extract", "long.csv"))
LONG = [(float(t), math.log(float(y))) for t, y in zip(_run["t_h"], _run["current"])]
MX, MY = (sum(v) / len(LONG) for v in zip(*LONG))
SLOPE = sum((x - MX) * (y - MY) for x, y in LONG) / sum((x - MX) ** 2 for x, _ in LONG)
assert round(math.log(2) / -SLOPE, 1) == 10.5


def total(fast, shift):
    """Q in thousandths, for the slow half-life of 630 min and a clock that is shifted by some minutes."""
    p, q = math.log(2) / 630, math.log(2) / fast
    peak = middle(top(p, q), p, q)
    return 1000 * sum((y - middle(t + shift, p, q) / peak) ** 2 for t, y in READINGS)


assert [round(total(h, 0), 1) for h in (50, 57, 64)] == [4.8, 0.7, 4.7]
assert [min(range(40, 80), key=lambda h: total(h, s)) for s in (0, 5, -5)] == [57, 65, 49]


@figure("f1-07-lab-parabola", size=(FULL, 2.8), kind="graph",
        alt="Left: nine points of the logarithm of the current against the time in hours, which fall along a line from 4.6 to -0.1. "
            "Right: three valley curves of the sum of squares against the fast half-life, with lowest points at 49, 57 and 65 minutes, and a dashed line at 60.5 minutes.")
def lab_parabola(c):
    f = ph.Frame(c, (0, 80), (-1, 5), box=(0, 0, 8.0, 6.0))
    f.axes("t", "", "h", "", xticks=(0, 20, 40, 60, 80), yticks=(-1, 0, 1, 2, 3, 4, 5), over=0.3)
    c.curve(f.fn(lambda t: MY + SLOPE * (t - MX)), color=FIELD, width=1.4)
    c.points([f(x, y) for x, y in LONG], color=B, r=3.2)
    c.text((0.3, 6.45), "ln (current)", pos="right", gap=0)
    g = ph.Frame(c, (40, 75), (0, 10), box=(11.4, 0, 19.4, 6.0))
    g.axes("", "", "", "", xticks=(40, 50, 60, 70), yticks=(0, 5, 10), yticklabels=("0", "0.005", "0.010"), over=0.3)
    c.segment(g(60.54, 0), g(60.54, 10), color="muted", width=1.0, dash="dashed")
    for shift, colour, dash in ((-5, C, "dashed"), (0, B, "solid"), (5, FIELD, "dashed")):
        run = [(h / 4, total(h / 4, shift)) for h in range(160, 301)]
        c.curve([g(h, y) for h, y in run if y <= 10], color=colour, width=1.7, dash=dash)
    c.text(g(45.0, 4.6), r"$t - 5$", pos="center", color=C)
    c.text(g(53.2, 0.55), r"$t$", pos="center", color=B)
    c.text(g(71.0, 1.1), r"$t + 5$", pos="center", color=FIELD)
    c.text((11.7, 6.45), "Q", pos="right", gap=0)
    c.text((15.4, -1.1), "fast half-life (min)", pos="center")
    c.view(-0.9, 20.8, -1.5, 6.9)
