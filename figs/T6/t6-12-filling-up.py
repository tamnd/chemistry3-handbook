"""T6, Chapter 12, Section 12.2. Water fills up with oxygen in two vessels."""

# names
import math

from _t6 import GREY, LINE, REAL, TANK, TUBE, curve, mark, page, plot, says, words
from _t6_12 import CS

from chb.figlib import FULL, figure
# end

H = 2.75


@figure("t6-12-filling-up", size=(FULL, H), kind="graph",
        alt="The oxygen in water against the time for two vessels. Both curves start at zero, climb fast at first and end at the same height of 8.3 milligrams for each litre. The fast vessel has 95 percent after 60 seconds, the slow one after 300 seconds.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.35, 12.4, 5.7), (0, 420), (0, 9), (0, 60, 120, 180, 240, 300, 360, 420), (0, 2, 4, 6, 8), xlabel="time, s", ylabel="oxygen in the water, mg/L")
    c.segment(at(0, CS), at(420, CS), color=GREY, width=1.0, dash="dashed")
    words(c, at(340, 0)[0], at(0, 8.75)[1], "full: 8.3 mg/L", colour="mutedtext")
    for k, col in ((0.05, TANK), (0.01, REAL)):
        curve(c, at, lambda t, k=k: CS * (1 - math.exp(-k * t)), 0, 420, colour=col, width=2.2)
        mark(c, *at(3 / k, 0.95 * CS), colour=col)
        c.segment(at(3 / k, 0), at(3 / k, 0.95 * CS), color=col, width=0.9, dash="dotted")
    words(c, at(66, 0)[0], at(0, 7.45)[1], [r"$k_\mathrm{m}a = 0.05\ \mathrm{s^{-1}}$"], pos="right", colour=TANK)
    words(c, at(66, 0)[0], at(0, 6.8)[1], r"95\% after 60 s", pos="right", colour=TANK)
    words(c, at(180, 0)[0], at(0, 4.6)[1], [r"$k_\mathrm{m}a = 0.01\ \mathrm{s^{-1}}$"], pos="right", colour=REAL)
    words(c, at(180, 0)[0], at(0, 3.85)[1], r"95\% after 300 s", pos="right", colour=REAL)
    says(c, 13.35, 0.2, r"model, both values of $k_\mathrm{m}a$ are invented")
