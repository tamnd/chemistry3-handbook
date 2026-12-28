"""T6, Chapter 5, fig:hys-cooling-turned. One S and three lines: no cooling, cooling with w = 0.5 and with w = 1. Feed and wall have 310 K."""

from _t6 import MADE, REMOVED, page, says, words
from _t6_05 import ess, heats, hoop, line, same, states, tag

from chb.figlib import FULL, figure

N = {0: 3, 0.5: 3, 1: 1}
assert [len(states(310, w, 310)) for w in N] == list(N.values())
same(states(310, 1, 310)[0], 312.2, 0)


@figure("t6-05-cooling-turned", size=(FULL, 3.1), kind="graph",
        alt="The red S and three blue wavy lines that all start at 310 kelvins. The flattest one, without cooling, and the middle "
            "one meet the S three times. The steepest one meets it only once, at the foot.")
def views(c):
    page(c, FULL, 3.1)
    at = heats(c, (1.5, 1.4, 9.6, 6.5))
    ess(c, at, 290, 440)
    for w in N:
        line(c, at, 310, high=127, slope=1 + w, width=1.7)
        for t in states(310, w, 310):
            hoop(c, at(t, (1 + w) * (t - 310)), r=0.11)
        tag(c, at(310 + 127 / (1 + w), 127), f"$w = {w:g}$", dy=0.3, colour=REMOVED)
    words(c, 9.9, at(440, 118)[1], "heat made", pos="right", colour=MADE)
    words(c, 9.9, 3.7, ["More cooling:", "a steeper line,", "fewer rings"], pos="right", colour=REMOVED)
    says(c, 13.2, 0.35, "computed, an invented tank")
