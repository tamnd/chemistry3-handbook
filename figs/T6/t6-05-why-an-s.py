"""T6, Chapter 5, fig:hys-why-an-s. Why the heat made is an S: a speed that climbs and climbs, and a stock that ends."""

from _t6 import GREY, LINE, MADE, curve, page, root, says, words
from _t6_05 import ess, heats, speed, tag

from chb.figlib import FULL, figure

top = root(lambda t: 120 * speed(t) * 100 - 128, 330, 370)


@figure("t6-05-why-an-s", size=(FULL, 2.9), kind="graph",
        alt="The red S of the heat made. A thin red line leaves it at about 325 kelvins and shoots up out of the picture: the heat "
            "with a tank that is always full of A. A dashed line at 120 kelvins is the roof that the S comes close to.")
def views(c):
    page(c, FULL, 2.9)
    at = heats(c, (1.5, 1.4, 9.6, 6.1))
    ess(c, at, 290, 440)
    curve(c, at, lambda t: 120 * speed(t) * 100, 290, top, colour=MADE, width=1.0)
    c.segment(at(290, 120), at(440, 120), color=LINE, width=1.3, dash="dashed")
    c.path([at(top, 128), (7.0, 6.35), (9.8, 6.35)], color=GREY, width=0.7)
    words(c, 9.9, 6.35, ["always full of A"], pos="right", colour=MADE)
    words(c, 9.9, at(440, 120)[1], ["all of A: 120 K"], pos="right")
    words(c, 9.9, 4.0, ["Hotter is faster.", "But A runs out."], pos="right", colour="mutedtext")
    c.arrow(at(410, 60), at(383, 104), color=GREY, width=1.0)
    tag(c, at(410, 53), "the stock ends", colour=GREY)
    c.arrow(at(318, 50), at(331, 25), color=GREY, width=1.0)
    tag(c, at(312, 62), ["the speed", "climbs"], colour=GREY)
    says(c, 13.2, 0.35, "computed, an invented tank")
