"""T3, Chapter 2, fig:hzx-where-a-limit-comes-from. From the highest dose without a sign to the limit, in two steps of ten."""

import math

from _t3 import GREY, MASS, WRONG, page, says, words
from _t3_02 import axis
from chb.figlib import FULL, figure
from chb.figlib import physics as ph


@figure("t3-02-where-a-limit-comes-from", size=(FULL, 2.7), kind="graph",
        alt="An axis for the dose with steps of ten from 0.1 to 1000. Rings at 10, 30 and 100 are doses without a sign, and filled "
            "points at 300 and 1000 are doses with harm. Two arrows go from 100 to 10 and from 10 to 1, each with the words divided"
            " by ten. A bar at 1 is the limit.")
def views(c):
    page(c, FULL, 2.7)
    f = ph.Frame(c, (-1, 3.2), (0, 1), box=(0.8, 1.5, 12.7, 6.0))
    axis(c, 0.8, 12.9, 1.5, [(f(k, 0)[0], t) for k, t in zip(range(-1, 4), ("0.1", "1", "10", "100", "1000"), strict=True)])
    words(c, 6.75, 0.65, "dose for each day, on a scale with steps of ten")
    for d, hurt in ((10, 0), (30, 0), (100, 0), (300, 1), (1000, 1)):
        f.point(math.log10(d), 0.18, color=WRONG if hurt else MASS, r=3.4, hollow=not hurt)
    words(c, *f(1.5, 0.36), "no sign of harm", colour=MASS)
    words(c, *f(2.74, 0.36), "harm", colour=WRONG)
    c.segment(f(2, 0.24), f(2, 0.66), color=GREY, width=0.8, dash="dotted")
    c.arrow(f(2, 0.66), f(1.03, 0.66), color="ink", width=1.3)
    c.arrow(f(1, 0.66), f(0.03, 0.66), color="ink", width=1.3)
    words(c, *f(1.5, 0.82), ["divided by ten:", "animal and person"])
    words(c, *f(0.5, 0.82), ["divided by ten:", "you and me"])
    c.segment(f(0, 0), f(0, 0.75), color="ink", width=2.2)
    words(c, *f(-0.06, 0.36), "the limit", pos="left")
    says(c, 13.2, 6.5, "invented")
