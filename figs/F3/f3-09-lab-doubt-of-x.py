"""F3, Chapter 9, fig:fit-lab-doubt-of-x. How a doubt of x becomes a doubt of y, and the bars of the five gas standards."""

import math
import statistics

from _f3_09 import CYL, FRACTION, LINE, ORDER, RATIO, READ, REST, RUNS, SO2, near, rows, straight, tint, wfit

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

UX = {r["standard"]: float(r["standard_uncertainty_umol_per_mol"]) for r in rows("F3", "tn1900-so2", "extract", "standards.csv")}
RUN = [1e4 * statistics.stdev(RUNS[k]) / math.sqrt(10) for k in ORDER]
LABEL = [1e4 * SO2.b * UX[k] for k in ORDER]
BOTH = [math.hypot(a, b) for a, b in zip(RUN, LABEL, strict=True)]
assert [round(v, 1) for v in RUN] == [6.6, 4.7, 6.4, 6.4, 7.5] and [round(v, 1) for v in LABEL] == [3.0, 3.2, 3.2, 3.6, 4.0]
assert [round(v, 1) for v in BOTH] == [7.3, 5.7, 7.1, 7.3, 8.5]
W = wfit([FRACTION[k] for k in ORDER], [RATIO[k] for k in ORDER], [v / 1e4 for v in BOTH])
assert near(W.a, -0.0061, 4) and near(W.ua, 0.0023, 4) and near(W.b, 0.020153, 6) and near(W.ub, 0.000047, 6)
assert near((CYL - W.a) / W.b, 49.516, 3)


@figure("f3-09-lab-doubt-of-x", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="Left: a line and a point beside it. The distance to the side is u of x, and the distance upwards to the line is B times u of x. "
            "Right: three bars for each of five standards. From the runs 6.6, 4.7, 6.4, 6.4 and 7.5, from the label 3.0, 3.2, 3.2, "
            "3.6 and 4.0, and together 7.3, 5.7, 7.1, 7.3 and 8.5.")
def doubt_of_x(c, r):
    f = ph.Frame(c, (0, 10), (0, 7), box=(0, 0, 5.6, 4.2))
    f.axes(x="x", y="y", xticks=(), yticks=(), grid=False)
    straight(f, 0.6, 0.6, 0, 9.8)
    x, side = 3.4, 3.6
    h = 0.6 + 0.6 * x
    c.segment(f(x, h), f(x + side, h), color=READ, width=1.4)
    c.segment(f(x + side, h), f(x + side, h + 0.6 * side), color=REST, width=1.4)
    c.text(f(x + side / 2, h), r"$u(x)$", pos="below", gap=3, color=READ)
    c.text(f(x + side, h + 0.3 * side), r"$B\,u(x)$", pos="right", gap=3, color=REST)
    f.point(x + side, h, color=READ, r=2.6)
    c.caption = "to the side, and upwards"
    g = ph.Frame(r, (0, 5), (0, 10), box=(0, 0, 6.2, 4.2))
    g.axes(x="", y=r"10^4\,u", xticks=(), yticks=(0, 5, 10), grid=False)
    for i, k in enumerate(ORDER):
        for j, (vals, col, t) in enumerate(((RUN, READ, 0.3), (LABEL, LINE, 0.3), (BOTH, REST, 0.0))):
            a, b = i + 0.14 + 0.24 * j, i + 0.14 + 0.24 * (j + 1)
            r.polygon([g(a, 0), g(b, 0), g(b, vals[i]), g(a, vals[i])], color=None, fill=tint(col, t))
        r.text(g(i + 0.5, 0), k, pos="below", size="footnotesize", gap=3)
    for (words, col), x0 in zip((("runs", READ), ("label", LINE), ("both", REST)), (0.5, 1.9, 3.4), strict=True):
        r.text(g(x0, 9.6), words, pos="right", color=col, gap=0)
    r.caption = "the bars of the five"
