"""P7, Chapter 13, fig:pwr-same-cell-backward. A fuel cell and an electrolyser on one axis of current."""

from _p7_13 import DOTS, MARK, REST, graph, losses, measured, page, say

from chb.figlib import FULL, figure

TAKES = (2.0, 1.9)                                     # A/cm^2 and V of a membrane electrolyser, 2022
K = (TAKES[1] - REST) / sum(losses(TAKES[0]))


@figure("p7-13-same-cell-backward", size=(FULL, 2.9), kind="graph",
        alt="Voltage from 0 to 2 volts against current density from 2.5 taken at the left to 2.5 given at the right. A thin level line at 1.18. Right of zero fifteen dots fall from 0.87 to 0.62. Left of zero a dashed line climbs away from the level line "
            "to a square at 2.0 amperes for each square centimetre and 1.9 volts.")
def backward(c):
    page(c, FULL, 2.9)
    f = graph(c, (-2.5, 2.5), (0, 2.2), (1.3, 1.25, 12.8, 6.5), (-2, -1, 0, 1, 2), (0, 0.5, 1, 1.5, 2), "current density, A/cm²", "voltage of one cell, V", xl=["2", "1", "0", "1", "2"])
    c.segment(f(0, 0), f(0, 2.2), width=0.8)
    c.segment(f(-2.5, REST), f(2.5, REST), color="accent", width=1.0)
    say(c, f(1.9, REST), "at rest 1.18", pos="above", gap=3, color="accent")
    c.curve([f(-j, REST + K * sum(losses(j))) for j in [0.01 * 1.03**k for k in range(180)] if j <= 2.0], color="muted", width=1.1, dash="dashed")
    measured(c, [f(j, u) for j, u in DOTS], r=0.08)
    x, y = f(-TAKES[0], TAKES[1])
    c.path([(x - 0.11, y - 0.11), (x + 0.11, y - 0.11), (x + 0.11, y + 0.11), (x - 0.11, y + 0.11)], closed=True, fill="ink", layer=MARK)
    say(c, f(-1.25, 0.25), "takes current, makes hydrogen", pos="center")
    say(c, f(1.25, 0.25), "gives current, uses hydrogen", pos="center")
