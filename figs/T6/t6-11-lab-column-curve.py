"""T6, Chapter 11, data lab. The table of the slow run and the paper on which the reader draws it."""

# names
from _t6 import GREY, dot, page, plot, says, tint, words
from _t6_11 import LIQUID, at_time, washed

from chb.figlib import FULL, figure
# end

H = 3.3


@figure("t6-11-lab-column-curve", size=(FULL, H), kind="graph",
        alt="On the left a table of 13 rows: hours after the switch and the share of the salt still to come, from 1.00 at the start to 0.47 after 7 hours and 0 after 48. On the right squared paper from 0 to 50 hours and from 0 to 1, with the first three points in place and room for the others.")
def way(c):
    page(c, FULL, H)
    t, y, _ = washed("P22-slow")
    rows = ((0, 1.00), (1, 0.98), (2, 0.92), (3, 0.84), (5, 0.67), (7, 0.47), (10, 0.29), (14, 0.17), (19, 0.07), (25, 0.03), (32, 0.02), (40, 0.01), (48, 0.0))
    for h, s in rows:
        assert abs(at_time(t, y, h) - s) < 0.011, (h, s, at_time(t, y, h))
    words(c, 0.75, 7.75, "hours")
    words(c, 2.3, 7.75, "share left")
    c.segment((0.3, 7.45), (3.2, 7.45), color=GREY, width=0.8)
    for i, (h, s) in enumerate(rows):
        words(c, 0.75, 7.12 - 0.475 * i, str(h))
        words(c, 2.3, 7.12 - 0.475 * i, f"{s:.2f}")
    at = plot(c, (4.9, 1.9, 13.0, 7.2), (0, 50), (0, 1), (0, 10, 20, 30, 40, 50), (0, 0.5, 1), "hours after the switch", "share left", grid=True)
    for k in range(1, 25):
        c.segment(at(2 * k, 0), at(2 * k, 1), color=tint(GREY, 0.8), width=0.4)
    for k in range(1, 20):
        c.segment(at(0, k / 20), at(50, k / 20), color=tint(GREY, 0.8), width=0.4)
    for h, s in rows[:3]:
        dot(c, *at(h, s), colour=LIQUID)
    says(c, 13.35, 0.35, "measured by Cherkaev, read by us from his data")
