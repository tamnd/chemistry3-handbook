"""T2, Chapter 12, fig:mbr-problem-front. An invented exit curve of a bed of 1.5 m for a problem."""

from _t2 import GREY, page, says, words
from _t2_01 import graph
from _t2_12 import CARBON, rise

from chb.figlib import FULL, figure


@figure("t2-12-problem-front", size=(FULL, 2.5), kind="graph",
        alt="The exit of a bed against the time from 0 to 48 hours. The curve is at zero until about 20 hours, reaches 5 percent at "
            "24 hours, half at 30 hours, and 95 percent at 36 hours.")
def views(c):
    page(c, FULL, 2.5)
    g = graph(c, (1.4, 1.5, 11.4, 5.4), (0, 48), (0, 1.05), [0, 6, 12, 18, 24, 30, 36, 42, 48], [0, 0.25, 0.5, 0.75, 1], "time in hours", "gas at the exit, as a share of the entry")
    c.path([g(0.2 * i, rise(0.2 * i, 30, 6)) for i in range(241)], color=CARBON, width=2.1)
    for y in (0.05, 0.95):
        c.segment(g(0, y), g(48, y), color=GREY, width=0.7, dash="dashed")
    words(c, 11.55, g(0, 0.05)[1] + 0.05, "5 percent", pos="right", colour="mutedtext")
    words(c, 11.55, g(0, 0.95)[1], "95 percent", pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "invented")
