"""T6, Chapter 13, section 5. The two laws of the lengths."""

import math

from _t6 import GREY, REAL, TANK, page, plot, says, words
from _vessels import batch

from chb.figlib import FULL, figure

H = 2.7


@figure("t6-13-two-spreads", size=(FULL, H), kind="graph",
        alt="The share of chains with each length. The batch gives a narrow hill around 100 units, 4 percent of the chains at the top. The tank gives a long slope that begins at its highest point, 1 percent, at zero added units and still has a tail beyond 300. A dashed line marks the mean of 100 for both.")
def draw(c):
    page(c, FULL, H)
    at = plot(c, (1.6, 1.35, 11.2, 5.6), (0, 400), (0, 4.5), (0, 100, 200, 300, 400), (0, 1, 2, 3, 4), "units added to the chain", r"share of the chains, \%", grid=True)
    batch = [100 * math.exp(-100 + n * math.log(100) - math.lgamma(n + 1)) for n in range(401)]
    c.path([at(n, batch[n]) for n in range(50, 155)], color=REAL, width=2.4)
    c.path([at(n, 100 * (100 / 101) ** n / 101) for n in range(0, 401, 2)], color=TANK, width=2.4)
    c.segment(at(100, 0), at(100, 4.35), color=GREY, width=1.0, dash="dashed")
    words(c, *at(123, 3.2), "batch: 1.01", pos="right", colour=REAL)
    words(c, *at(175, 0.62), "tank: 1.99", pos="right", colour=TANK)
    words(c, *at(255, 2.35), ["The numbers are", "the dispersities."], pos="right", colour="mutedtext")
    says(c, 13.35, 0.2, "computed")
