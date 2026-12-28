"""T6, Chapter 5, fig:hys-check-which-falls. One crossing of another tank, enlarged."""

from _t6 import LINE, MADE, REMOVED, page, plot, says, words
from _t6_05 import hoop, tag, wavy

from chb.figlib import FULL, figure


@figure("t6-05-check-which-falls", size=(FULL, 2.5), kind="graph",
        alt="Two lines cross in one ring. The red line of the heat made climbs steeply, and the blue wavy line of the heat removed "
            "climbs less steeply. Left of the ring blue is higher, right of it red.")
def views(c):
    page(c, FULL, 2.5)
    at = plot(c, (1.8, 1.1, 8.6, 5.1), (0, 10), (0, 10), (), (), "", "heat")
    c.path([at(3, 0.6), at(7, 9.4)], color=MADE, width=2.4)
    wavy(c, at(0.4, 2.9), at(9.6, 7.1))
    hoop(c, at(5, 5), r=0.16)
    words(c, 5.2, 0.7, "temperature of the tank", colour="mutedtext")
    tag(c, at(7, 9.4), "heat made", dx=0.15, pos="right", colour=MADE)
    tag(c, at(9.6, 7.1), "heat removed", dx=0.15, pos="right", colour=REMOVED)
    c.arrow(at(5.4, 2.2), at(7.4, 2.2), color=LINE, width=2.0)
    tag(c, at(6.4, 1.3), "a push", colour=LINE)
    says(c, 13.2, 0.3, "drawn, an invented tank")
