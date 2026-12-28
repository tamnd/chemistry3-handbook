"""T6, Chapter 5, fig:hys-loop-of-history. The two roads in one graph: a loop."""

from _t6 import BACK, GREY, LINE, MADE, REMOVED, mark, page, says, tint, words
from _t6_05 import BENDS, LIGHTS, OUT, branch, feedof, loop, states, tag

from chb.figlib import FULL, figure

top, low = states(LIGHTS + 0.01)[-1], states(OUT - 0.01)[0]


@figure("t6-05-loop-of-history", size=(FULL, 3.2), kind="graph",
        alt="The temperature of the tank against that of the feed. A blue road below goes to the right and jumps up at 312 kelvins "
            "of feed. A red road above goes to the left and falls down at 272 kelvins. A dashed line joins the two edges in "
            "between: the middle state.")
def views(c):
    page(c, FULL, 3.2)
    at = loop(c, (1.7, 1.4, 9.4, 6.9), tt=(270, 280, 290, 300, 310, 320))
    c.path([at(OUT, 255), at(LIGHTS, 255), at(LIGHTS, 450), at(OUT, 450)], closed=True, color=None, width=0, fill=tint(GREY, 0.88), layer=BACK)
    branch(c, at, 265.05, BENDS[0], REMOVED)
    branch(c, at, BENDS[0], BENDS[1], LINE, width=1.4, dash="dashed")
    branch(c, at, BENDS[1], states(320)[-1], MADE)
    c.arrow(at(LIGHTS, BENDS[0] + 2), at(LIGHTS, top - 2), color=MADE, width=1.8)
    c.arrow(at(OUT, BENDS[1] - 2), at(OUT, low + 3), color=REMOVED, width=1.8)
    c.arrow(at(283, 293), at(297, 307), color=REMOVED, width=1.3)
    c.arrow(at(300, 430), at(288, 417), color=MADE, width=1.3)
    for t in BENDS:
        mark(c, *at(feedof(t), t), "ink", r=0.09)
    tag(c, at(293, 330), "the middle state", colour=LINE)
    tag(c, at(292, 437), "the way down", dx=-0.3, colour=MADE)
    tag(c, at(302, 283), "the way up", colour=REMOVED)
    words(c, 9.8, at(0, 420)[1], ["lights at 312 K"], pos="right", colour=MADE)
    words(c, 9.8, at(0, 376)[1], ["goes out at 272 K"], pos="right", colour=REMOVED)
    words(c, 9.8, at(0, 335)[1], ["in the grey field", "both are possible"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed, an invented tank")
