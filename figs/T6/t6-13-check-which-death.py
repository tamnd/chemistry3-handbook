"""T6, Chapter 13, section 2. Three plants to compare."""

from _t6 import REAL, TANK, TUBE, curve, page, plot, says, words
from _t6_13 import left, turned

from chb.figlib import FULL, figure

H = 2.65


@figure("t6-13-check-which-death", size=(FULL, H), kind="graph",
        alt="Conversion of three plants over a year. U stays high for half a year and then falls ever faster, to zero at the end. V falls, jumps back up in the middle of the year and falls again. W falls fast in the first weeks and then hardly any more.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.3, 11.6, 5.7), (0, 365), (0, 1), (0, 100, 200, 300), (0, 0.25, 0.5, 0.75, 1), "day", "conversion", grid=True)
    curve(c, at, lambda t: turned(6 * max(0.0, 1 - t / 355)), 0, 355, colour=TUBE, width=2.2)
    for a, b in ((0, 180), (182, 365)):
        curve(c, at, lambda t, a=a: turned((2.6 if a == 0 else 2.0) * left(t - a, 105)), a, b, colour=TANK, width=2.2, dash="dashed")
    c.path([at(180, turned(2.6 * left(180, 105))), at(182, turned(2.0))], color=TANK, width=1.2, dash="dotted")
    curve(c, at, lambda t: turned(0.38 + 1.35 * left(t, 30)), 0, 365, colour=REAL, width=2.2)
    words(c, *at(262, 0.89), "U", colour=TUBE)
    words(c, 11.8, at(365, turned(2.0 * left(183, 105)))[1], "V", pos="right", colour=TANK)
    words(c, 11.8, at(365, turned(0.38))[1] - 0.05, "W", pos="right", colour=REAL)
    says(c, 13.35, 0.2, "invented numbers")
