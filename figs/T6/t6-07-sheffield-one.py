"""T6, Chapter 7, section 5. Test 1.1 of Sheffield: one tank, measured, beside what an ideal tank would give."""

import math

from _t6 import TANK, curve, dot, page, plot, says, words
from _t6_07 import FULL, READINGS, SLOPE, TESTS, figure, record, same

H = 3.1
ROWS = READINGS["1.1"]
ZERO = ROWS[0][1]
VOLUME, FLOW = TESTS["1.1"]
START, TAU = 6500 / VOLUME, record("1.1")["tau"]                              # g/L, s
same(TAU, 265.4, 1)


@figure("t6-07-sheffield-one", size=(FULL, H), kind="graph",
        alt="Measured salt in the outlet of one stirred laboratory tank over ten minutes. The points climb within twenty seconds to ten grams in a litre, fall to a third within a minute, and then make a long low tail. A dashed curve shows the ideal tank with all the salt mixed in: it starts at 6.7 and falls slowly, and it is lower than the points at first and higher later.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.4, 1.75, 12.4, 6.7), (0, 10.4), (0, 11), (0, 2, 4, 6, 8, 10), (0, 2, 4, 6, 8, 10), "minutes", "salt in g/L")
    for t, x in ROWS:
        if t <= 620:
            dot(c, *at(t / 60, max(0, 1000 * SLOPE * (x - ZERO))), r=0.055)
    curve(c, at, lambda m: START * math.exp(-60 * m / TAU), 0, 10.2, colour=TANK, width=2.0, dash="dashed")
    words(c, *at(1.3, 8.2), "measured, one tank with a stirrer", pos="right")
    words(c, *at(3.6, 3.7), "ideal tank with all the salt", pos="right", colour=TANK)
    says(c, 13.3, 0.3, "measured: Bangert and others, 2026, test 1.1, own zero")
