"""T6, Chapter 4, section 4. The rate along the adiabatic line of the shift: up first, down later."""

# names
from _t6 import GREY, LINE, MADE, curve, mark, page, plot, says, words
from _t6_04 import FIRST_X, RISE, far, rate, same

from chb.figlib import FULL, figure
# end

H = 3.2


@figure("t6-04-rate-along-the-line", size=(FULL, H), kind="graph",
        alt="The rate along the line of the bed against the conversion. It starts at 1, climbs to 2.05 at conversion 0.55 and then falls faster and faster. At 0.8 it is 1.4, at 0.9 it is 0.7, and at 0.957 it is zero. A flat dashed line at 1 with a slope down shows the same reaction held at 300 degrees.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.7, 1.4, 9.8, 6.7), (0, 1), (0, 2.4), (0, 0.2, 0.4, 0.6, 0.8, 1), (0, 0.5, 1, 1.5, 2), "conversion", "rate, the inlet is 1", grid=True)
    f = lambda x: rate(300 + RISE * x, x)
    same(f(0.55), 2.05, 2)
    curve(c, at, lambda x: rate(300, x), 0, far(300), colour=LINE, width=1.5, dash="dashed")
    curve(c, at, f, 0, FIRST_X, colour=MADE, width=2.6, n=300)
    mark(c, *at(0.55, f(0.55)), "ink", r=0.1)
    words(c, *at(0.03, 2.0), ["warmth wins"], pos="right", colour=MADE)
    words(c, 10.2, 5.4, ["the CO gets rare, and the", "way back opens"], pos="right", colour=MADE)
    c.segment((10.1, 5.4), at(0.83, 1.35), color=GREY, width=0.8)
    words(c, *at(0.12, 0.42), "held at 300 °C", pos="right")
    says(c, 13.35, 0.4, "computed, invented speed")
