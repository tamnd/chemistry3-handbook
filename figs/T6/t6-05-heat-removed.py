"""T6, Chapter 5, fig:hys-heat-removed. The heat that the stream carries away against the temperature of the tank, for a feed of 300 K."""

from _t6 import GREY, REMOVED, page, says, words
from _t6_05 import heats, line, tag

from chb.figlib import FULL, figure


@figure("t6-05-heat-removed", size=(FULL, 2.75), kind="graph",
        alt="A graph of heat against the temperature of the tank from 290 to 440 kelvins. A blue wavy straight line starts at zero "
            "at 300 kelvins and climbs by one kelvin for each kelvin, to 120 at 420 kelvins. A small step shows 20 to the right and "
            "20 up.")
def views(c):
    page(c, FULL, 2.75)
    at = heats(c, (1.5, 1.4, 9.6, 5.7))
    line(c, at, 300)
    c.path([at(350, 50), at(370, 50), at(370, 70)], color=GREY, width=1.1)
    tag(c, at(360, 50), "20 K", dy=-0.25, colour=GREY)
    tag(c, at(370, 60), "20 K", dx=0.1, pos="right", colour=GREY)
    c.arrow((3.2, 3.2), (at(300, 0)[0] + 0.05, at(300, 0)[1] + 0.12), color=GREY, width=1.0)
    words(c, 3.2, 3.5, ["starts at the feed"], colour=GREY)
    words(c, 9.9, 5.2, ["heat removed", r"$T - T_0$"], pos="right", colour=REMOVED)
    words(c, 9.9, 2.9, ["one kelvin hotter,", "one kelvin more", "goes out"], pos="right", colour="mutedtext")
    says(c, 13.2, 0.35, "computed")
