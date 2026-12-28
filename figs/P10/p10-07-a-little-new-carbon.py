"""P10, Chapter 7, section 4. What a laboratory reads when a part of the carbon is new."""

import math

from _p10_07 import GREY, MEAN, curve, page, plot, says, words

from chb.figlib import FULL, figure

H = 3.3


def reads(age, p):
    """The radiocarbon age, in thousands, of a sample of this age with the part p of new carbon."""
    return -MEAN / 1000 * math.log((1 - p) * math.exp(-age * 1000 / MEAN) + p)


assert round(1000 * reads(40, 0.01), -2) == 32800 and round(1000 * reads(5.7, 0.01)) == 5617 and round(-MEAN * math.log(0.01)) == 36993


@figure("p10-07-a-little-new-carbon", size=(FULL, H), kind="graph",
        alt="The age that is read against the age of a clean sample, both to 60 thousand years. The dashed line is the clean sample. With a thousandth of new carbon the curve bends away after 35 thousand years and levels near 55 thousand. With one percent it levels at 37 thousand, and with five percent at 24 thousand.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.15, 10.6, 7.35), (0, 60), (0, 60), (0, 20, 40, 60), (0, 20, 40, 60), "age of the clean sample BP, in thousands", "the age that is read, in thousands", grid=True)
    c.segment(at(0, 0), at(60, 60), color=GREY, width=1.4, dash="dashed")
    words(c, *at(47, 57), "clean", colour="mutedtext")
    for p, what, colour in ((0.001, r"0.1 \%", "#0F6868"), (0.01, r"1 \%", "#1D4ED8"), (0.05, r"5 \%", "#BE123C")):
        curve(c, at, lambda t, q=p: reads(t, q), 0, 60, colour=colour, width=2.0)
        words(c, 10.8, at(0, reads(60, p))[1], what, pos="right", colour=colour)
    words(c, 12.1, at(0, 12)[1], ["part of", "new carbon"], colour="mutedtext")
    says(c, 13.35, 0.2, "model")
