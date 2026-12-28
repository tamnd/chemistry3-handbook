"""T6, Chapter 11, section 2. Salt that is washed out of a column of crushed rock, slow and fast."""

# names
import math

from _t6 import LINE, REAL, TANK, TUBE, dot, page, plot, says, words
from _t6_09 import same
from _t6_11 import LIQUID, at_time, grain, packed, washed

from chb.figlib import FULL, figure
# end

H = 2.95


@figure("t6-11-cape-town-pulse", size=(FULL, H), kind="graph",
        alt="The share of the salt that is still in the column against the hours after the switch, for two flows of water. In the slow run it stays near 1 for an hour, is 0.47 after 7 hours, 0.17 after 14 and 0.03 after 25 hours. In the fast run it falls to 0.46 after 2 hours and 0.06 after 7. Beside the graph a column of rock with a drop of water at the top.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (4.6, 1.8, 12.9, 6.5), (0, 40), (0, 1), (0, 10, 20, 30, 40), (0, 0.5, 1), "hours after the switch to plain water", "share of the salt still to come", grid=True)
    for run, colour in (("P22-slow", TANK), ("P22-fast", TUBE)):
        t, y, _ = washed(run)
        keep = [(u, v) for u, v in zip(t, y) if u <= 40]
        last = None
        for u, v in keep:
            p = at(u, v)
            if last is None or math.dist(p, last) > 0.13:
                dot(c, *p, colour=colour, r=0.05)
                last = p
    same(at_time(*washed("P22-slow")[:2], 7), 0.47, 2)
    same(at_time(*washed("P22-fast")[:2], 2), 0.46, 2)
    words(c, *at(11.5, 0.38), "slow: 0.095 litres in an hour", pos="right", colour=TANK)
    words(c, *at(10.7, 0.055), "fast: 0.28", pos="right", colour=TUBE)
    for x, y in packed(1.03, 1.6, 2.97, 5.3, 0.165, shake=0.5):
        grain(c, x, y, 0.15, colour=REAL)
    c.path([(1.0, 5.5), (1.0, 1.55), (3.0, 1.55), (3.0, 5.5)], color=LINE, width=2.0)
    c.path([(2.0, 6.5), (2.0, 5.95)], color=LIQUID, width=1.6, arrow="->")
    c.path([(2.0, 1.5), (2.0, 0.95)], color=LIQUID, width=1.6, arrow="->")
    words(c, 2.0, 6.85, "water, drop by drop")
    c.segment((0.7, 1.55), (0.7, 5.3), width=0.9)
    words(c, 0.35, 3.4, ["30", "cm"])
    words(c, 2.0, 0.6, "a cell reads the salt")
    says(c, 13.35, 0.3, "measured at the University of Cape Town")
