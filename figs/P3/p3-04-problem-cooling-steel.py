"""P3, Chapter 4, fig:one-problem-cooling-steel. Steel cools in oil: two equal areas."""

import math

from _p3_04 import COLD, ENTROPY, HEAT, area, page, ph, say

from chb.figlib import FULL, figure

H = 3.0
C, TS, TO = 600, 1073.15, 313.15
LOST, WON = C * math.log(TS / TO), C * (TS - TO) / TO
assert (round(LOST), round(WON), round(WON - LOST)) == (739, 1456, 717)


@figure("p3-04-problem-cooling-steel", size=(FULL, H), kind="graph",
        alt="The plane of temperature and entropy. The curve of the steel falls from 1073 kelvin at zero to 313 kelvin at 739 joules per kelvin. The line of the oil runs at 313 kelvin from zero to 1456. The areas under "
            "both are equal. A bracket marks the 717 that are left over.")
def steel(c):
    page(c, FULL, H)
    f = ph.Frame(c, (0, 1700), (0, 1200), box=(1.3, 1.2, 11.3, 6.6))
    f.axes("S", "T", "J/K", "K", xticks=(0, 500, 1000, 1500), yticks=(0, 313, 500, 1000), over=0.25, grid=False)
    curve = [(LOST * k / 60, TS * math.exp(-LOST * k / 60 / C)) for k in range(61)]
    assert abs(curve[-1][1] - TO) < 1e-6
    area(c, f, [(0, TO), *curve], HEAT, 0.72)
    area(c, f, [(LOST, 0), (WON, 0), (WON, TO), (LOST, TO)], COLD, 0.7)
    area(c, f, [(0, 0), (LOST, 0), (LOST, TO), (0, TO)], "#6B7280", 0.8)
    c.path([f(*p) for p in curve], color=HEAT, width=1.8)
    c.arrow(f(*curve[30]), f(*curve[32]), color=HEAT, width=1.8)
    c.arrow(f(0, TO), f(WON, TO), color=COLD, width=1.8)
    say(c, *f(330, 760), "steel", HEAT, "right", gap=0)
    say(c, *f(1100, TO), "oil", COLD, "above", gap=3)
    say(c, *f(370, 160), "under both", "mutedtext")
    x0, x1, y = f(LOST, 0)[0], f(WON, 0)[0], 0.62
    for x in (x0, x1):
        c.segment((x, y - 0.12), (x, y + 0.12), color=ENTROPY, width=1.0)
    c.arrow((x0, y), (x1, y), color=ENTROPY, width=1.0, both=True)
    say(c, (x0 + x1) / 2, y, "left over", ENTROPY, "below", gap=3)
