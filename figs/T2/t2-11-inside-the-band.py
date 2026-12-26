"""T2, Chapter 11, fig:scd-inside-the-band. A model: the limit of solubility, the line where births begin, and two ways from hot to cold."""

from _t2 import BACK, MOLECULES, WATER, WRONG, page, tint, words
from _t2_01 import graph
from _t2_11 import dot
from chb.figlib import FULL, figure


@figure("t2-11-inside-the-band", size=(FULL, 3.1), kind="phase-map",
        alt="Dissolved solid against the temperature. A solid line climbs to the right, and a dashed line runs above it. One path "
            "from hot to cold stays between the two lines. The other one crosses the dashed line and then falls down to the solid "
            "one.")
def views(c):
    page(c, FULL, 3.1)
    g = graph(c, (1.3, 1.3, 10.0, 6.7), (25, 75), (0, 1), [30, 50, 70], [], "temperature in °C", "dissolved solid", low=0.78)
    sat = lambda t: 0.12 + 0.62 * ((t - 25) / 50) ** 1.5
    top = lambda t: sat(t) + 0.17
    ts = [25 + i / 2 for i in range(101)]
    c.path([g(t, sat(t)) for t in ts], color=WATER, width=2.0)
    c.path([g(t, top(t)) for t in ts], color=WRONG, width=1.2, dash="dashed")
    c.path([g(t, sat(t)) for t in ts] + [g(t, top(t)) for t in reversed(ts)], closed=True, color=None, fill=tint(MOLECULES, 0.88), layer=BACK)
    start = (70, sat(70) + 0.07)
    c.path([g(t / 2, sat(t / 2) + 0.07) for t in range(140, 59, -1)], color=MOLECULES, width=2.0, arrow="->")
    c.path([g(*start), g(52, start[1] - 0.03), g(47, start[1] - 0.07), g(41, sat(41) + 0.06), g(33, sat(33) + 0.015)], color="ink", width=1.6, arrow="->")
    assert start[1] - 0.03 > top(52)
    dot(c, g(*start), "ink")
    words(c, *g(69, start[1] + 0.115), "start, hot", pos="right")
    words(c, *g(50.5, start[1] + 0.05), "births", pos="center", colour=WRONG)
    words(c, 10.2, g(0, sat(75))[1] - 0.1, ["limit of", "solubility"], pos="right", colour=WATER)
    words(c, 10.2, g(0, top(75))[1] + 0.1, ["births", "begin"], pos="right", colour=WRONG)
    words(c, *g(61, 0.19), "slow at first: stays in the band", colour=MOLECULES)
    words(c, *g(37, 0.72), ["fast at first:", "jumps out"], colour="ink")
