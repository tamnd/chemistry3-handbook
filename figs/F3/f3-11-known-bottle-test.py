"""F3, Chapter 11, fig:man-known-bottle-test. Two laboratories test themselves with the known tablets."""

import math

from _f3_11 import IN, IODINE, KNOWN, NIST, OUT, mean, near, stdev, tint

from chb.figlib import FULL, figure


@figure("f3-11-known-bottle-test", size=(FULL, 1.75), kind="graph",
        alt="An axis from 115 to 150 with a band around 130.9. L118 stands at 141.0 with a bar that is hardly longer than the dot, far from the "
            "band. L123 stands at 131.3 inside the band with a long bar from 125 to 137.5.")
def known_bottle_test(c):
    def x(v):
        return 1.0 + 5.2 * (v - 115) / 35
    u0 = 3.3
    c.polygon([(x(NIST - u0), 0), (x(NIST + u0), 0), (x(NIST + u0), 1.4), (x(NIST - u0), 1.4)], fill=tint(KNOWN, 0.8), color=tint(KNOWN, 0.8), width=0.2)
    c.segment((x(NIST), 0), (x(NIST), 1.4), color=KNOWN, width=0.9)
    c.text((x(NIST), 1.4), "certified, 130.9", pos="above", color=KNOWN)
    c.segment((x(115), 0), (x(150), 0), width=0.6)
    for t in range(115, 151, 5):
        c.tick((x(t), 0))
        c.label((x(t), 0), str(t), pos="below", size="footnotesize", tick=True, gap=3)
    c.text((x(132.5), -0.42), "iodine, mg in 1 kg", pos="center")
    for y, name, words, color, limit in ((1.0, "L118", "fails", OUT, 6.7), (0.45, "L123", "passes", IN, 14)):
        m, u = mean(IODINE[name]), stdev(IODINE[name]) / math.sqrt(3)
        assert near(2 * math.hypot(u, u0), limit, 1 if limit < 10 else 0) and (abs(m - NIST) > limit) == (name == "L118")
        c.segment((x(m - u), y), (x(m + u), y), color=color, width=1.6)
        for e in (-u, u):
            c.segment((x(m + e), y - 0.08), (x(m + e), y + 0.08), color=color, width=1.2)
        c.point((x(m), y), color=color, r=3)
        c.text((x(115), y), name, pos="left", gap=6, color=color)
        c.text((x(150), y), words, pos="right", gap=2, color=color)
