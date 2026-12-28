"""T6, Chapter 5, fig:hys-plane-of-t-and-x. The map of the tank with a feed of 300 K: temperature to the right, conversion upwards, and an arrow at each place."""

from _t6 import MADE, REMOVED, TANK, mark, page, plot, says, words
from _t6_05 import COLD, HOT, RIDGE, field, share

from chb.figlib import FULL, figure


@figure("t6-05-plane-of-t-and-x", size=(FULL, 3.4), kind="graph",
        alt="A map with temperature from 290 to 450 kelvins and conversion from 0 to 1, full of grey arrows of equal length. All "
            "arrows lead to a slanted line from 300 kelvins and 0 to 420 kelvins and 1, and there they turn left or right. Three "
            "points lie on the line: 301 kelvins and 0.01, 343 and 0.35, 419 and 0.99.")
def views(c):
    page(c, FULL, 3.4)
    at = plot(c, (1.6, 1.4, 9.9, 7.3), (290, 450), (0, 1), (300, 320, 340, 360, 380, 400, 420, 440), (0, 0.2, 0.4, 0.6, 0.8, 1), "temperature of the tank, K", "conversion")
    c.segment(at(300, 0), at(420, 1), color=TANK, width=1.2)
    field(c, at, [297 + 10.5 * i for i in range(15)], [0.05 + 0.1 * i for i in range(10)])
    for t, ink in ((COLD, REMOVED), (RIDGE, "ink"), (HOT, MADE)):
        mark(c, *at(t, share(t)), ink, r=0.13)
    words(c, 10.2, at(0, 0.97)[1], ["hot: 419 K, 0.99"], pos="right", colour=MADE)
    words(c, 10.2, at(0, 0.36)[1], ["middle:", "343 K, 0.35"], pos="right")
    words(c, 10.2, at(0, 0.06)[1], ["cold: 301 K, 0.01"], pos="right", colour=REMOVED)
    words(c, 10.2, at(0, 0.68)[1], ["blue line:", r"$T = T_0 + X\,\Delta T_\mathrm{ad}$"], pos="right", colour=TANK)
    says(c, 13.2, 0.35, "computed, an invented tank")
