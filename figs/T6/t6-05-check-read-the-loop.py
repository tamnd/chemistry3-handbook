"""T6, Chapter 5, fig:hys-check-read-the-loop. The loop with a feed of 290 K marked."""

from _t6 import GREY, LINE, MADE, REMOVED, page, says, words
from _t6_05 import BENDS, LIGHTS, OUT, branch, loop, states, tag

from chb.figlib import FULL, figure

top, low = states(LIGHTS + 0.01)[-1], states(OUT - 0.01)[0]


@figure("t6-05-check-read-the-loop", size=(FULL, 2.9), kind="graph",
        alt="The loop of the tank temperature against the feed temperature, with a dotted upright line at a feed of 290 kelvins. "
            "The line cuts the lower road, the dashed middle piece and the upper road.")
def views(c):
    page(c, FULL, 2.9)
    at = loop(c, (1.7, 1.4, 9.4, 6.1))
    branch(c, at, 265.05, BENDS[0], REMOVED)
    branch(c, at, BENDS[0], BENDS[1], LINE, width=1.4, dash="dashed")
    branch(c, at, BENDS[1], states(320)[-1], MADE)
    c.arrow(at(LIGHTS, BENDS[0] + 2), at(LIGHTS, top - 2), color=GREY, width=1.4)
    c.arrow(at(OUT, BENDS[1] - 2), at(OUT, low + 3), color=GREY, width=1.4)
    c.segment(at(290, 255), at(290, 450), color="ink", width=1.6, dash="dotted")
    tag(c, at(290, 443), "290 K", dx=0.1, pos="right")
    words(c, 9.8, 4.2, ["Which one", "is it?"], pos="right")
    says(c, 13.2, 0.35, "computed, an invented tank")
