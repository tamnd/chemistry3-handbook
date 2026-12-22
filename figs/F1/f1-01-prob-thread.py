"""F1, Chapter 1, fig:uni-prob-thread. The fuel of a car, laid along the road as a thread, and the cut through it."""

import math

from _f1_01 import NUMBER, UNIT, WHOLE

from chb.figlib import FULL, figure, tint

AREA = 6.0e-3 / 1e5 * 1e6                      # mm²
SIDE, ROUND = math.sqrt(AREA), 2 * math.sqrt(AREA / math.pi)
assert round(AREA, 3) == 0.060 and round(SIDE, 3) == 0.245 and round(ROUND, 3) == 0.276


@figure("f1-01-prob-thread", size=(FULL, 1.75), panels=2, kind="drawing",
        alt="Panel a: a car drives to the right on a road, and a thin orange thread of fuel lies behind it. The thread is marked 100 kilometres "
            "long and 6.0 litres. Panel b: the thread from its end, much larger, with a question mark for its thickness.")
def prob_thread(road, cut):
    c = road
    c.fixed = 1.0
    c.view(0, 6.2, -1.15, 2.6)
    c.segment((0, 0), (6.2, 0), color="muted", width=1.2)
    c.segment((0.1, 0.1), (4.35, 0.1), color=UNIT, width=3.0)
    c.polygon([(4.2, 0.35), (6.2, 0.35), (6.2, 0.85), (5.75, 0.95), (5.4, 1.4), (4.6, 1.4), (4.3, 0.95), (4.2, 0.9)], fill=tint(NUMBER, 0.55),
              color=NUMBER, width=1.0)
    c.polygon([(4.6, 0.95), (4.75, 1.27), (5.32, 1.27), (5.55, 0.95)], fill="white", color=NUMBER, width=0.7)
    for x in (4.7, 5.75):
        c.circle((x, 0.28), 0.27, fill="ink", color="none")
        c.circle((x, 0.28), 0.11, fill="white", color="none")
    c.arrow((2.1, -0.45), (0.1, -0.45), color="ink", width=0.9)
    c.arrow((2.3, -0.45), (4.4, -0.45), color="ink", width=0.9)
    c.text((2.2, -0.9), "100 km", pos="center")
    c.text((2.1, 0.6), "6.0 L of fuel", pos="center", color=UNIT)

    c = cut
    c.fixed = 1.0
    c.view(0, 6.2, -1.15, 2.6)
    for k in range(9):
        c.circle((2.1 + 0.16 * (8 - k), 0.75 + 0.05 * (8 - k)), 0.95, fill=tint(UNIT, 0.45), color="none")
    c.circle((2.1, 0.75), 0.95, fill=tint(UNIT, 0.7), color=UNIT, width=1.2)
    c.arrow((2.1, 0.75), (1.15, 0.75), color=WHOLE, width=1.2)
    c.arrow((2.1, 0.75), (3.05, 0.75), color=WHOLE, width=1.2)
    c.text((2.1, 1.15), "?", pos="center", color=WHOLE)
    c.text((2.7, -0.9), "the thread from its end", pos="center")
