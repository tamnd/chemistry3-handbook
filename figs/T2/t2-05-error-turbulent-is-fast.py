"""T2, Chapter 5, fig:cnv-error-turbulent-is-fast. Fast syrup is smooth and slow water is wild."""

from _t2 import STILL, SUGAR, WATER, says, words
from _t2_05 import LIQUID, MARK, eddy, math, page, rect, stream, ten

from chb.figlib import FULL, figure

DIAMETER = 0.025                                                     # m
WATER_RE = 0.2 * DIAMETER * LIQUID["rho"] / LIQUID["eta"]
SYRUP_RE = 1100.0                                                    # from the page before the figure
assert round(WATER_RE, -2) == 5000


@figure("t2-05-error-turbulent-is-fast", size=(FULL, 2.6), kind="graph",
        alt="An axis of the Reynolds number from 100 to 100000 with a band from 2100 to 4000. A pipe with syrup and straight long arrows "
            "stands on the left of the band at 1100. A pipe with water, short arrows and curls stands on the right of it at 5000.")
def views(c):
    page(c, FULL, 2.6)
    y = 1.6
    at = lambda re: 1.0 + 11.4 * (math.log10(re) - 2) / 3                                            # noqa: E731
    rect(c, at(2100), y, at(4000), 6.1, colour=None, fill=STILL, k=0.8, width=0)
    c.arrow((0.7, y), (12.9, y), color="ink", width=1.0)
    for k in range(2, 6):
        c.segment((at(10**k), y - 0.1), (at(10**k), y + 0.1), color="ink", width=0.8)
        words(c, at(10**k), y - 0.45, ten(k))
    words(c, 6.7, 0.45, "Reynolds number")
    words(c, (at(2100) + at(4000)) / 2, 6.35, "in between", colour=STILL)
    for a, ink, re, name, speed in ((0.7, SUGAR, SYRUP_RE, "syrup", "2 m/s"), (7.7, WATER, WATER_RE, "water", "0.2 m/s")):
        rect(c, a, 3.2, a + 4.4, 4.7, colour=None, fill=ink, k=0.85, width=0)
        for z in (3.2, 4.7):
            c.segment((a, z), (a + 4.4, z), color="ink", width=1.6)
        words(c, a + 2.2, 5.75, f"{name}, {speed}", colour=ink)
        words(c, a + 2.2, 5.2, "fast and smooth" if name == "syrup" else "slow and wild", colour=ink)
        c.segment((at(re), y), (at(re), 3.2), color=ink, width=1.0, dash="dashed")
        c.circle((at(re), y), 0.1, fill=ink, color="ink", width=0.7, layer=MARK)
        words(c, at(re) + (0.15 if name == "water" else -0.15), 2.3, f"{round(re, -2):.0f}", pos="right" if name == "water" else "left", colour=ink)
    for z in (3.5, 3.95, 4.4):
        stream(c, (0.95, z), (4.8, z), colour=SUGAR, width=1.3)
    for i in range(6):
        eddy(c, 8.15 + 0.7 * i, 3.75 + 0.4 * (i % 2), 0.27, turn=1 if i % 2 else -1, start=i, width=0.9)
    says(c, 13.2, 0.45, "computed")
