"""T6, Chapter 5, fig:hys-stays-lit. The way back: the tank stays hot until the feed is below 272 K."""

from _t6 import GREY, MADE, REMOVED, page, says, words
from _t6_05 import BENDS, LIGHTS, OUT, branch, loop, states, tag

from chb.figlib import FULL, figure

low = states(OUT - 0.01)[0]


@figure("t6-05-stays-lit", size=(FULL, 3.1), kind="graph",
        alt="The temperature of the tank against that of the feed. From the right a red curve comes down slowly from 440 to 375 "
            "kelvins, while the feed goes from 320 down to 272 kelvins. There a blue arrow falls straight down to 272 kelvins. A "
            "thin grey line shows the way up with its jump at 312 kelvins.")
def views(c):
    page(c, FULL, 3.1)
    at = loop(c, (1.7, 1.4, 9.4, 6.6))
    branch(c, at, 265.05, BENDS[0], GREY, width=1.0)
    c.segment(at(LIGHTS, BENDS[0]), at(LIGHTS, states(LIGHTS + 0.01)[-1]), color=GREY, width=1.0)
    branch(c, at, BENDS[1], states(320)[-1], MADE)
    c.arrow(at(OUT, BENDS[1] - 2), at(OUT, low + 3), color=REMOVED, width=2.4)
    c.arrow(at(303, 408), at(287, 390), color=MADE, width=1.4)
    tag(c, at(300, 370), ["the feed gets colder,", "the tank stays hot"], colour=MADE)
    tag(c, at(OUT, 320), ["272 K of feed:", "it goes out"], dx=0.2, pos="right", colour=REMOVED)
    words(c, 9.8, at(0, 350)[1], ["thin line:", "the way up"], pos="right", colour=GREY)
    says(c, 13.2, 0.35, "computed, an invented tank")
