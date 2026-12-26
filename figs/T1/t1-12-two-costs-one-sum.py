"""T1, Chapter 12, Section 4. The cost of the lost gas, the cost of pumping and their sum against the argon in the purge."""

from _t1 import page
from _t1_12 import GAS, PLANT, best, costs, dot, line, plot, words

from chb.figlib import FULL, figure

H = 3.3


@figure("t1-12-two-costs-one-sum", size=(FULL, H), kind="graph",
        alt="Three curves against the percent of argon in the purge, from 5 to 60. The red curve, lost gas, falls from 19 to below 1. The blue-grey curve, pumping, rises slowly from 3.2 to 9.8. The black curve is their sum. It falls to its lowest point, 7.8 at 33 percent, and rises again. At 10 percent it stands at 12.9. The red and the blue-grey curve cross near 19 percent, to the left of the lowest point.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.2, 12.4, 7.0), (0, 60), (0, 24), range(0, 61, 10), range(0, 25, 4), xlabel="argon in the purge, percent",
              ylabel="cost, in moles of fresh gas", grid=True)
    line(c, at, lambda a: costs(a / 100)[0], 4.2, 60, top=23.3, color=GAS, width=1.6)
    line(c, at, lambda a: costs(a / 100)[1], 4.2, 60, color=PLANT, width=1.6)
    line(c, at, lambda a: sum(costs(a / 100)), 4.7, 60, top=23.6, color="ink", width=2.2)
    a = 100 * best()
    p = at(a, sum(costs(a / 100)))
    c.segment(at(a, 0), p, color="muted", width=0.9)
    dot(c, p, r=0.12)
    words(c, p[0], p[1] + 0.42, "lowest, 7.8", halo=True)
    p = at(10, sum(costs(0.1)))
    dot(c, p)
    words(c, p[0] + 0.2, p[1] + 0.12, "12.9", pos="right", halo=True)
    words(c, *at(54, 11.4), "sum", halo=True)
    words(c, *at(54, 6.9), "pumping", colour=PLANT, halo=True)
    words(c, *at(54, 2.2), "lost gas", colour=GAS, halo=True)
