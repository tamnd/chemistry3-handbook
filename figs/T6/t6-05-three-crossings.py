"""T6, Chapter 5, fig:hys-three-crossings. Heat made and heat removed for a feed of 300 K, with the three steady states."""

from _t6 import GREY, MADE, REMOVED, page, says, words
from _t6_05 import COLD, HOT, RIDGE, ess, heats, hoop, line, tag

from chb.figlib import FULL, figure


@figure("t6-05-three-crossings", size=(FULL, 3.1), kind="graph",
        alt="A graph of heat against the temperature of the tank. The red S of the heat made and the blue wavy line of the heat "
            "removed cross three times. Rings mark the crossings at 301, 343 and 419 kelvins.")
def views(c):
    page(c, FULL, 3.1)
    at = heats(c, (1.5, 1.4, 9.6, 6.6))
    ess(c, at, 290, 440)
    line(c, at, 300, high=127)
    for t, dx, dy in ((COLD, 0.2, 1.25), (RIDGE, -0.5, 0.32), (HOT, 0.2, -0.45)):
        hoop(c, at(t, t - 300))
        tag(c, at(t, t - 300), f"{t:.0f} K", dx=dx, dy=dy)
    c.segment(at(303.5, 23), at(301.8, 5), color=GREY, width=0.8)
    words(c, 9.9, at(440, 117)[1], "heat made", pos="right", colour=MADE)
    words(c, 9.9, at(440, 128)[1], "heat removed", pos="right", colour=REMOVED)
    words(c, 9.9, 3.6, ["Three rings:", "heat made is", "heat removed."], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed, an invented tank")
