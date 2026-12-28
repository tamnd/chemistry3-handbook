"""T6, Chapter 2, fig:rfd-tank-at-rest. The balance of a tank at rest: what flows in, what flows out and what reacts."""

from _t6 import box_line, dot, page, says, words
from _vessels import tank

from chb.figlib import FULL, figure


@figure("t6-02-tank-at-rest", size=(FULL, 3.0), kind="apparatus",
        alt="A stirred tank with a dotted line round it. An arrow brings the flow with the inlet concentration, an arrow takes the "
            "same flow with the outlet concentration away, and inside A reacts at the rate r in the volume V.")
def views(c):
    page(c, FULL, 3.0)
    t = tank(c, 6.7, 1.9, w=3.2, h=2.9, reach=1.2)
    box_line(c, 4.65, 1.5, 8.75, 6.35)
    words(c, 3.55, 5.95, "flow in")
    words(c, 2.2, 5.1, r"$\dot V\,c_0$")
    words(c, 10.35, 3.65, r"$\dot V\,c$", pos="right")
    words(c, 9.3, 4.4, "flow out", pos="right")
    words(c, 5.95, 3.15, r"$r\,V$")
    words(c, 9.4, 5.95, "in = out + reacts", pos="right")
    words(c, 6.7, 0.95, "the outlet is the liquid of the tank", colour="mutedtext")
    says(c, 13.2, 0.35, "not to scale")
