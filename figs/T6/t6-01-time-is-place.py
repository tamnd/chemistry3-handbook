"""T6, Chapter 1, section 3. The same curve over the time of a batch and over the length of a tube."""

import math

from _t6 import GREY, TUBE, curve, page, plot, says, words
from _t6_01 import FULL, figure
from _vessels import batch, tube

H = 3.1


@figure("t6-01-time-is-place", size=(FULL, H), kind="graph",
        alt="Two graphs with the same falling curve. Left, the share of A in a batch against the time in minutes, from 0 to 10. Right, the share of A in a tube against the place, from 0 to 10 metres, when the liquid runs one metre in a minute.")
def way(c):
    page(c, FULL, H)
    for k, (colour, name, axis) in enumerate(((GREY, "batch", "time in minutes"), (TUBE, "tube", "metres from the inlet"))):
        x0 = 1.4 + 6.7 * k
        at = plot(c, (x0, 1.2, x0 + 4.9, 5.4), (0, 10), (0, 1), (0, 5, 10), (0, 0.5, 1), axis, "share of A that is left")
        curve(c, at, lambda x: math.exp(-0.2 * x), 0, 10, colour=colour, width=2.3)
        if k == 0:
            batch(c, x0 + 3.9, 3.5, w=1.0, h=1.1)
        else:
            tube(c, x0 + 2.6, 4.4, length=1.8, h=0.5, reach=0.3, left=lambda s: math.exp(-2 * s))
        words(c, x0 + 3.55, 3.05 if k == 0 else 3.75, name, colour=colour)
    says(c, 13.3, 7.4, "computed: 0.2 chances in a minute, one metre in a minute")
