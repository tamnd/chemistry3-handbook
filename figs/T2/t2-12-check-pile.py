"""T2, Chapter 12, fig:mbr-check-pile. An invented profile across two films and a membrane, for the check questions."""

import math

from _t2 import GREY, STILL, hatch, page, says, words
from _t2_01 import graph
from _t2_12 import SALT

from chb.figlib import FULL, figure


@figure("t2-12-check-pile", size=(FULL, 2.6), kind="graph",
        alt="The salt along a line through a membrane. On the left of the membrane it is close to zero. On the right it is high, "
            "highest at the membrane, and falls through a film to the value of the stream.")
def views(c):
    page(c, FULL, 2.6)
    g = graph(c, (1.4, 1.5, 10.4, 5.5), (0, 90), (0, 60), [], [0, 20, 40, 60], "place", "salt in g/L")
    hatch(c, *g(40, 0), *g(48, 60))
    c.path([g(0, 1), g(40, 1)], color=SALT, width=2.1)
    c.path([g(48 + i * 22 / 40, 35 + 20 * (math.exp(1.2 * (1 - i / 40)) - 1) / (math.exp(1.2) - 1)) for i in range(41)] + [g(90, 35)], color=SALT, width=2.1)
    for x in (22, 70):
        c.segment(g(x, 0), g(x, 60), color=GREY, width=0.6, dash="dashed")
    words(c, g(11, 0)[0], g(0, 50)[1], "left")
    words(c, g(31, 0)[0], g(0, 50)[1], "film")
    words(c, g(59, 0)[0], g(0, 12)[1], "film")
    words(c, g(80, 0)[0], g(0, 50)[1], "right")
    words(c, 10.65, g(0, 30)[1], ["hatched:", "the membrane"], pos="right", colour=STILL)
    says(c, 13.2, 0.35, "invented")
