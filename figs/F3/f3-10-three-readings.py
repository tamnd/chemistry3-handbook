"""F3, Chapter 10, fig:odd-three-readings. The third of three readings moves away, and s grows with it."""

import math

from _f3_10 import FAR, READ, farthest, mean, near, stdev

from chb.figlib import FULL, figure

PLACES = (21.0, 23.0, 25.0)


@figure("f3-10-three-readings", size=(FULL, 2.9), kind="graph",
        alt="Three number lines from 20 to 25 millilitres. Two readings stay at 20.10. The third stands at 21, at 23 and at 25. A bar of the "
            "length s begins at the mean, 20.4, 21.07 and 21.73. It is 0.52, 1.67 and 2.83 long, and each time the third reading is 1.155 "
            "bars away from the mean.")
def three_readings(c):
    assert all(abs(farthest([20.1, 20.1, v]) - 2 / math.sqrt(3)) < 1e-9 for v in PLACES)

    def x(v):
        return 2.45 * (v - 20)
    for k, v in enumerate(PLACES):
        y = 5.0 - 2.5 * k
        d = [20.1, 20.1, v]
        m, s = mean(d), stdev(d)
        assert near(m, (20.4, 21.07, 21.73)[k], 2) and near(s, (0.52, 1.67, 2.83)[k], 2)
        c.segment((x(20), y), (x(25.2), y), width=0.6)
        for t in range(20, 26):
            c.tick((x(t), y))
            if k == 2:
                c.label((x(t), y), str(t), pos="below", size="footnotesize", tick=True, gap=16)
        for h in (0, 1):
            c.point((x(20.1), y + 0.14 + 0.2 * h), color=READ, r=2.8)
        c.point((x(v), y + 0.14), color=FAR, r=2.8)
        c.polygon([(x(m), y), (x(m) - 0.16, y - 0.3), (x(m) + 0.16, y - 0.3)], fill=FAR, color=FAR, width=0.4)
        if k == 0:
            c.text((x(m) + 0.24, y - 0.24), "mean", pos="right", color=FAR, gap=1)
        c.polygon([(x(m), y + 0.6), (x(m + s), y + 0.6), (x(m + s), y + 0.78), (x(m), y + 0.78)], fill=READ, color=READ, width=0.4)
        c.segment((x(m), y), (x(m), y + 0.78), color="muted", width=0.6)
        c.segment((x(v), y + 0.3), (x(v), y + 0.95), color="muted", width=0.6)
        c.text((x(m), y + 1.08), f"$s = {s:.2f}$", pos="right", color=READ, gap=0)
        c.text((x(v), y + 1.2), "1.155 bars" if k else "1.155 bars from the mean", pos="center" if k else "right", color=FAR, gap=0)
    c.text((x(22.6), -1.15), "third reading in mL, beside two readings of 20.10", pos="center", gap=0)
