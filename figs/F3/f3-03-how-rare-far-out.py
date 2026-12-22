"""F3, Chapter 3, fig:sca-how-rare-far-out. The share of a bell that lies farther out, on an axis of powers of ten."""

import math

from _f3_03 import MEAN, READ, M, S, within

from chb.figlib import WIDE, figure
from chb.figlib import physics as ph

LONE = (82 - M) / S
assert round(LONE, 1) == 4.7 and 3.6e5 < 1 / (1 - within(LONE)) < 3.75e5
ODDS = {1: 3, 2: 22, 3: 370}
assert all(round(1 / (1 - within(k))) == n for k, n in ODDS.items())


@figure("f3-03-how-rare-far-out", size=(WIDE, 2.4), aspect="auto", kind="graph",
        alt="A curve that falls faster and faster. Across is the distance from the mean in standard deviations, from 0 to 5.2, "
            "and up is the share of readings that lie farther out, from 1 to one in ten million. At 1 it is one in 3, at 2 "
            "one in 22, at 3 one in 370, and at 4.7, the lone result of the rod, one in 370,000. A level line marks "
            "one in 100.")
def how_rare_far_out(c):
    f = ph.Frame(c, (0, 5.4), (-7, 0.3))
    names = {0: "1", -2: "1 in 100", -4: "1 in 10,000", -6: "1 in 1,000,000"}
    f.axes("", "", over=(0, 0), xticks=range(6), yticks=list(names), yticklabels=[""] * 4)
    for y, name in names.items():
        c.text(f(-0.12, y), name, pos="left", gap=0, size="footnotesize")
    c.text(f(0, 0.85), "share that lies farther out", pos="right", gap=0)
    c.text(f(2.7, -8.6), "distance from the mean, in units of s", pos="center")
    c.path([f(0, -2), f(5.4, -2)], color="ink", width=0.8, dash="dashed")
    c.text(f(5.35, -1.6), "one of the 100 results", pos="left", gap=0)
    pts = [5.2 * i / 100 for i in range(101)]
    c.path([f(x, math.log10(1 - within(x))) for x in pts], color=READ, width=1.4)
    for k, n in ODDS.items():
        y = math.log10(1 - within(k))
        c.point(f(k, y), color=READ, r=2.7)
        x, up, side = (k + 0.1, 0.35, "right") if k == 2 else (k - 0.12, -0.42, "left")
        c.text(f(x, y + up), f"1 in {n}", pos=side, gap=0, color=READ)
    y = math.log10(1 - within(LONE))
    c.point(f(LONE, y), color=MEAN, r=3.0)
    c.text(f(LONE - 0.15, y - 0.3), "0.082: 1 in 370,000", pos="left", gap=0, color=MEAN)
