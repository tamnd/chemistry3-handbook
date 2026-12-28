"""T6, Chapter 5, fig:hys-jump-up. The temperature of a tank that starts cold, while the feed gets warmer."""

from _t6 import GREY, MADE, REMOVED, page, says, words
from _t6_05 import BENDS, LIGHTS, branch, loop, states, tag

from chb.figlib import FULL, figure

top = states(LIGHTS + 0.01)[-1]


@figure("t6-05-jump-up", size=(FULL, 3.1), kind="graph",
        alt="The temperature of the tank against that of the feed. From the left a blue curve climbs slowly from 265 to 324 "
            "kelvins. At a feed of 312 kelvins a red arrow goes straight up to 432 kelvins, and from there a red curve goes on to "
            "the right.")
def views(c):
    page(c, FULL, 3.1)
    at = loop(c, (1.7, 1.4, 9.4, 6.6))
    branch(c, at, 265.05, BENDS[0], REMOVED)
    c.arrow(at(LIGHTS, BENDS[0] + 2), at(LIGHTS, top - 2), color=MADE, width=2.4)
    branch(c, at, top, states(320)[-1], MADE)
    c.segment(at(LIGHTS, 255), at(LIGHTS, BENDS[0] - 1), color=GREY, width=0.8, dash="dotted")
    p, q = at(275, 284), at(292, 301)
    c.arrow(p, q, color=REMOVED, width=1.4)
    tag(c, at(281, 326), ["the feed gets warmer,", "the tank follows"], colour=REMOVED)
    tag(c, at(LIGHTS, 380), ["312 K of feed:", "it jumps"], dx=-0.2, pos="left", colour=MADE)
    words(c, 9.8, at(0, 440)[1], ["hot, and it", "stays hot"], pos="right", colour=MADE)
    words(c, 9.8, 3.6, ["110 degrees", "in a few minutes"], pos="right", colour="mutedtext")
    assert 105 < top - BENDS[0] < 111
    says(c, 13.2, 0.35, "computed, an invented tank")
