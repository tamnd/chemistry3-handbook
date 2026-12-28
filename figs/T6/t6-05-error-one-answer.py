"""T6, Chapter 5, fig:hys-error-one-answer. The wrong idea beside the graph of the tank, for one feed of 295 K."""

from _t6 import GREY, LINE, MADE, REMOVED, RIGHT, WRONG, cross, hook, page, plot, says, words
from _t6_05 import BENDS, branch, hoop, same, states, tag

from chb.figlib import FULL, figure

one = states(295)
same(one[0], 296, 0)
same(one[2], 413, 0)


@figure("t6-05-error-one-answer", size=(FULL, 3.0), kind="graph",
        alt="Left, crossed out, the wrong idea: a graph with one single rising line, so that each feed has one temperature of the "
            "tank. Right the graph of the tank: a lower blue road and an upper red road. Above a feed of 295 kelvins there are two "
            "rings, at 296 and at 413 kelvins.")
def views(c):
    page(c, FULL, 3.0)
    words(c, 3.2, 7.15, "the wrong idea", colour=WRONG)
    words(c, 9.7, 7.15, "the tank", colour=RIGHT)
    p = plot(c, (1.4, 1.65, 5.0, 5.8), (265, 320), (255, 450), (295,), (), "feed, K", "tank")
    c.path([p(265, 280), p(320, 425)], color=GREY, width=2.2)
    c.segment(p(295, 255), p(295, 280 + 145 * 30 / 55), color=GREY, width=1.0, dash="dotted")
    hoop(c, p(295, 280 + 145 * 30 / 55))
    tag(c, p(284, 425), "one answer", colour=GREY)
    cross(c, 4.6, 2.35, r=0.25)
    at = plot(c, (7.4, 1.65, 11.6, 5.8), (265, 320), (255, 450), (295,), (), "feed, K", "tank")
    branch(c, at, 265.05, BENDS[0], REMOVED)
    branch(c, at, BENDS[0], BENDS[1], LINE, width=1.0, dash="dashed")
    branch(c, at, BENDS[1], states(320)[-1], MADE)
    c.segment(at(295, 255), at(295, one[2]), color=GREY, width=1.0, dash="dotted")
    for t in (one[0], one[2]):
        hoop(c, at(295, t))
    tag(c, at(295, 413), "413 K", dx=-0.1, dy=0.35, pos="left", colour=MADE)
    tag(c, at(295, 296), "296 K", dx=0.15, dy=-0.3, pos="right", colour=REMOVED)
    hook(c, 11.1, 2.35, r=0.25)
    says(c, 13.2, 0.35, "computed, an invented tank")
