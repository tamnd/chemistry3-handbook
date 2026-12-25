"""T1, Chapter 7, Section 2. The parts of propane and butane at 20 degrees Celsius, and their sum."""

from _t1 import page, words
from _t1_07 import A, B, BUT, GREY, LIQ, PROP, bubble, plot, ring

from chb.figlib import FULL, figure

H = 3.1
assert (round(0.5 * A[20], 2), round(0.5 * B[20], 2), round(bubble(0.5), 2)) == (4.18, 1.04, 5.22)


@figure("t1-07-two-parts-of-the-pressure", size=(FULL, H), kind="graph",
        alt="Pressure in bar against the share of propane in the liquid, at 20 degrees Celsius. The part of propane is a line from 0 up to 8.36. The part of butane is a line from 2.08 down to 0. The sum is a line on top from 2.08 to 8.36. At the share one half, propane gives 4.18, butane 1.04 and the sum is 5.22 bar.")
def way(c):
    page(c, FULL, H)
    at = plot(c, (1.3, 1.35, 9.6, 6.75), (0, 1), (0, 9), (0, 0.25, 0.5, 0.75, 1), (0, 2, 4, 6, 8), "Share of propane in the liquid", "Pressure, bar", grid=True, tick=lambda v: f"{v:g}")
    c.path([at(0, 0), at(1, A[20])], color=PROP, width=1.6)
    c.path([at(0, B[20]), at(1, 0)], color=BUT, width=1.6)
    c.path([at(0, B[20]), at(1, A[20])], color=LIQ, width=2.2)
    c.segment(at(0.5, 0), at(0.5, bubble(0.5)), color=GREY, width=0.9, dash="dashed")
    for p, colour, dx, dy in ((0.5 * B[20], BUT, 0.2, 0.34), (0.5 * A[20], PROP, 0.2, -0.3), (bubble(0.5), LIQ, -0.2, 0.3)):
        ring(c, at(0.5, p), colour)
        words(c, at(0.5, 0)[0] + dx, at(0, p)[1] + dy, f"{p:.2f}", pos="right" if dx > 0 else "left", colour=colour)
    words(c, 9.8, at(0, A[20])[1] + 0.2, "the sum", pos="right", colour=LIQ)
    words(c, 9.8, at(0, A[20])[1] - 0.35, "part of propane", pos="right", colour=PROP)
    words(c, 9.8, at(0, 0)[1] + 0.25, "part of butane", pos="right", colour=BUT)
