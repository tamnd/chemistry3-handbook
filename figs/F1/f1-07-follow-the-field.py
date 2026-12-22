"""F1, Chapter 7, fig:req-follow-the-field. The walk along the slopes from eight to two, with 1, 2 and 6 steps."""

import math

from _f1_07 import B, C, K2, walk

from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("f1-07-follow-the-field", size=(FULL, 2.5), kind="graph",
        alt="Three graphs of the technetium from 0 to 6 hours. A walk of one straight step ends at 30.8, a walk of two steps at "
            "42.7 and a walk of six steps at 47.9. The smooth curve ends at 50.0, always above the walk.")
def follow_the_field(c):
    for i, (n, end) in enumerate(((1, "30.8"), (2, "42.7"), (6, "47.9"))):
        f = ph.Frame(c, (0, 6), (0, 100), box=(6.9 * i, 0, 6.9 * i + 5.3, 5.8))
        f.axes("", "", "", "", xticks=(0, 3, 6), xticklabels=("0", r"3\,\mathrm{h}", r"6\,\mathrm{h}"), yticks=(0, 50, 100), over=0.25)
        c.curve(f.fn(lambda t: 100 * math.exp(-K2 * t)), color="muted", width=1.2)
        points = walk(lambda t, y: -K2 * y, 100, 6, n)
        assert f"{points[-1][1]:.1f}" == end
        c.path([f(*p) for p in points], color=B, width=1.5)
        c.points([f(*p) for p in points[:-1]], color=B, r=2.4)
        c.points([f(*points[-1])], color=C, r=3.2)
        c.text(f(5.75, points[-1][1] - 7), end, pos="below left", gap=0, color=C)
        c.text(f(0.4, 8), f"{n} step" + ("s" if n > 1 else ""), pos="right", gap=0)
    c.view(-0.8, 20.6, -0.8, 6.4)
