"""A1, Chapter 14, fig:qua-ring. The mean number of days until the chart rings, for a method at peace and for a shift by one standard deviation, against the place of the limits."""

import math
from statistics import NormalDist

from _a1_14 import GREY, LIMIT, page, tint, words

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

BELL = NormalDist()


def days(limit, shift=0.0):
    """The mean number of days until the first value beyond the limits, in standard deviations."""
    return 1 / (BELL.cdf(-limit - shift) + 1 - BELL.cdf(limit - shift))


assert (round(days(3)), round(days(2)), round(days(3, 1)), round(days(2, 1), 1)) == (370, 22, 44, 6.2)


@figure("a1-14-ring-or-sleep", size=(FULL, 2.45), aspect="auto", kind="graph",
        alt="The number of days, on a scale in steps of ten from 1 to 10000, against the place of the limits from 1.5 to 4 standard deviations. The grey line for false alarms goes from 7 over 22 at two and 370 at "
            "three to 16 thousand at four. The red line for a shift of one standard deviation goes from 3 over 6 and 44 to 740.")
def ring(c):
    page(c, FULL, 2.45)
    f = ph.Frame(c, (1.5, 4), (0, 4.3), box=(1.4, 1.15, 10.2, 5.7))
    f.axes("", "", "", "", xticks=(1.5, 2, 2.5, 3, 3.5, 4), yticks=(0, 1, 2, 3, 4), yticklabels=("1", "10", "100", "1000", "10{,}000"), grid=True, over=0.15)
    xs = [1.5 + 2.5 * k / 100 for k in range(101)]
    c.segment(f(3, 0), f(3, 4.3), color="ink", width=1.0, dash="dashed")
    c.curve(f.pts(xs, [math.log10(days(x)) for x in xs]), color=GREY, width=2.6)
    c.curve(f.pts(xs, [math.log10(days(x, 1)) for x in xs]), color=LIMIT, width=2.6)
    for shift, ink in ((0, GREY), (1, LIMIT)):
        c.circle(f(3, math.log10(days(3, shift))), 0.11, n=24, fill="white", color=ink, width=1.8)
        words(c, tuple(f(3, math.log10(days(3, shift))) + (0.2, -0.25)), str(round(days(3, shift))), pos="right", colour=ink)
    words(c, (10.4, f(0, math.log10(days(4)))[1]), "a false alarm", pos="right", colour="mutedtext")
    words(c, (10.4, f(0, math.log10(days(4, 1)))[1]), "a true alarm after", pos="right", colour=LIMIT)
    words(c, (10.4, f(0, math.log10(days(4, 1)))[1] - 0.45), "a shift by $1s$", pos="right", colour=LIMIT)
    words(c, (1.5, 6.0), "days until it rings, on average", pos="right", colour="mutedtext")
    words(c, (10.2, 0.3), "limits at so many $s$ from the middle", pos="left", colour="mutedtext")
