"""T6, Chapter 8, the milestone. The whole record of test 3.1."""

import math

from _t6 import REAL, TANK, WRONG, curve, page, plot, says, words
from _t6_08 import FULL, R31, figure, salt, same

H = 3.1
ROWS = salt("3.1")
FULL_TANK = 6500 / 973                                    # g/L, all the salt in the ideal tank at once
same(FULL_TANK, 6.7, 1)
same(max(v for _, v in ROWS), 5.98, 2)


@figure("t6-08-milestone-curve", size=(FULL, H), kind="graph",
        alt="Salt in g/L against time from 0 to 1306 seconds. The measured curve climbs to 6.0 within half a minute and falls. The mean at 184 seconds and the space time of 292 seconds are marked. A thin dashed curve of an ideal tank with all the salt starts at 6.7 and runs above the measured curve after the first moments. The space between the two is the salt that is missing.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 12.3, 6.3), (0, 1350), (0, 7), (0, 300, 600, 900, 1200), (0, 2, 4, 6), "time in s", "salt at the outlet in g/L")
    c.path([at(0, 0), *[at(t, v) for t, v in ROWS], at(ROWS[-1][0], 0)], closed=True, color=None, width=0, fill="#E3E5E9")
    c.path([at(t, v) for t, v in ROWS], color=REAL, width=2.2)
    curve(c, at, lambda t: FULL_TANK * math.exp(-t / R31["tau"]), 0, 1306, TANK, width=1.3, dash="dashed")
    for t, name, colour, top in ((R31["mean"], f"mean {R31['mean']:.0f} s", WRONG, 5.45), (R31["tau"], f"space time {R31['tau']:.0f} s", TANK, 4.45)):
        c.segment(at(t, 0), at(t, top), color=colour, width=1.3)
        words(c, at(t, 0)[0] + 0.12, at(0, top)[1] - 0.05, name, pos="right", colour=colour)
    x, y = at(560, FULL_TANK * math.exp(-560 / R31["tau"]))
    c.segment((x + 0.05, y + 0.08), (x + 0.7, y + 0.75), color=TANK, width=0.9)
    words(c, x + 0.8, y + 0.85, "an ideal tank with all the salt", pos="right", colour=TANK)
    words(c, at(1306, 0)[0], at(0, 0)[1] + 0.45, "end of the record", pos="left", colour="mutedtext")
    says(c, 13.3, 0.35, "measured, test 3.1; dashed line computed")
