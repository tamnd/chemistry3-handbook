"""T4, Chapter 6, Section 3. How far and how fast against the temperature."""

import math

from _t4_06 import BACK, CURVE, FULL, GREY, STEP, curve, figure, page, plot, rect, says, tint, trioxide, words

H = 3.1


def fast(t):
    """A model of the speed as a share of the speed at 620 °C, with a barrier of 90 kJ/mol."""
    return math.exp(-90000 / 8.314 * (1 / (t + 273.15) - 1 / 893.15))


@figure("t4-06-why-not-200", size=(FULL, H), kind="graph",
        alt="A graph from 200 to 750 degrees Celsius with two curves. The conversion at equilibrium stays near 100 percent up to 400 degrees and then falls to 26 percent at 750. The speed is nearly zero at 200 and at 300 degrees and climbs steeply from about 400 degrees on. The parts below 420 and above 620 degrees are grey. Between them is the window in which the catalyst works.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.2, 11.9, 6.5), (200, 750), (0, 100), (200, 300, 420, 520, 620, 700), (0, 20, 40, 60, 80, 100), "temperature, °C", "how far, percent")
    for a, b in ((200, 420), (620, 750)):
        rect(c, *at(a, 0), *at(b, 100), colour=None, width=0, fill=tint(GREY, 0.82), layer=BACK)
    curve(c, at, lambda t: 100 * trioxide(t), 200, 750, CURVE, 2.2)
    curve(c, at, lambda t: 70 * fast(t), 200, 648, STEP, 2.2)
    words(c, at(290, 0)[0], at(0, 88)[1], "how far (computed)", colour=CURVE)
    words(c, at(300, 0)[0], at(0, 14)[1], "how fast (model)", colour=STEP)
    words(c, at(310, 0)[0], at(0, 50)[1], ["The melt is stiff.", "Nothing happens."])
    words(c, at(520, 0)[0], at(0, 50)[1], ["the window", "of the melt"])
    words(c, at(687, 0)[0], at(0, 12)[1], ["The melt", "suffers."])
    says(c, 13.3, 7.15, "computed, with a model for the speed")
