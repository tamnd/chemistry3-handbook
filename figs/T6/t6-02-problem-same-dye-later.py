"""T6, Chapter 2, fig:rfd-problem-same-dye-later. Runs 802 and 1003 of data/P4/frere-enzyme, and run 1003 moved to the left by 36 s."""

from _t6 import GREY, TANK, TUBE, dot, page, plot, says, words
from _t6_02 import enzyme, same

from chb.figlib import FULL, figure


@figure("t6-02-problem-same-dye-later", size=(FULL, 3.4), kind="graph",
        alt="Three rows of points of dye against time. Run 1003 falls from 63.5 to 43 in 60 seconds. Run 802 starts at 50.8. The "
            "points of run 1003, moved to the left by 36 seconds, start at 50.9 and lie on the points of run 802.")
def views(c):
    page(c, FULL, 3.4)
    R = enzyme()
    a, b = R["1003"], R["802"]
    same(dict(a)[36.0], 50.90, 2)
    same(b[0][1], 50.76, 2)
    at = plot(c, (1.4, 1.5, 12.6, 7.0), (0, 62), (40, 66), (0, 12, 24, 36, 48, 60), (40, 45, 50, 55, 60, 65), "time, s", "dye left, µmol/L")
    for t, s in a:
        if t <= 60:
            dot(c, *at(t, s), colour=TUBE, r=0.08)
    for t, s in b:
        if t <= 60 and s > 40:
            dot(c, *at(t, s), colour=TANK, r=0.08)
    for t, s in a:
        if 36 <= t <= 96 and s > 40:
            c.circle(at(t - 36, s), 0.15, fill=None, color=TUBE, width=1.2)
    c.arrow(at(35, 50.9), at(2, 50.9), color=GREY, width=1.0, dash="dashed")
    words(c, *at(19, 52), "36 s to the left", colour="mutedtext")
    words(c, *at(22, 57.7), "run 1003", pos="right", colour=TUBE)
    words(c, *at(14, 43.2), "run 802", pos="left", colour=TANK)
    says(c, 13.2, 0.35, "measured")
