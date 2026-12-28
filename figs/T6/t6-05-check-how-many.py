"""T6, Chapter 5, fig:hys-check-how-many. One S and three lines for three feeds."""

from _t6 import MADE, REMOVED, page, says, words
from _t6_05 import ess, heats, line, states, tag

from chb.figlib import FULL, figure

FEEDS = {"P": 262, "Q": 295, "R": 325}
assert [len(states(f)) for f in FEEDS.values()] == [1, 3, 1]
assert states(262)[0] < 263 and states(325)[0] > 440


@figure("t6-05-check-how-many", size=(FULL, 3.0), kind="graph",
        alt="The red S and three parallel blue wavy lines P, Q and R. The line P starts at the coldest feed on the left, Q in the "
            "middle and R at the warmest feed on the right.")
def views(c):
    page(c, FULL, 3.0)
    at = heats(c, (1.5, 1.4, 9.8, 6.3), ts=(255, 455), tt=(260, 280, 300, 320, 340, 360, 380, 400, 420, 440), top=135)
    ess(c, at, 255, 455)
    for name, f in FEEDS.items():
        line(c, at, f, high=127, width=1.7)
        tag(c, at(f + 127, 127), name, dy=0.3, colour=REMOVED)
    words(c, 10.1, at(440, 118)[1], "heat made", pos="right", colour=MADE)
    words(c, 10.1, 3.6, ["P, Q and R:", "heat removed", "for three feeds"], pos="right", colour=REMOVED)
    says(c, 13.2, 0.35, "computed, an invented tank")
