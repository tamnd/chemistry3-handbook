"""B2, Chapter 11, fig:mtc-field. The voltage of a wall of 5 nm, and what air can stand."""

from _b2_11 import ELECTRON, GREY, WATER, page, proton, rect, say, tint, wall
from chb.figlib import FULL, figure

H = 2.9


@figure("b2-11-field-in-a-thin-wall", size=(FULL, H), kind="drawing",
        alt="Two gaps of 5 nanometres side by side, each between a row of plus signs above and a row of minus signs below. In the left one is the "
            "wall with its oil, and it holds 160 millivolts. In the right one is air, and at 15 millivolts a spark jumps. Two bars below them "
            "compare 160 with 15.")
def draw(c):
    page(c, FULL, H)
    for x, t in ((3.4, "a wall of lipids"), (10.2, "a gap with air")):
        say(c, x, 7.05, r"\textbf{" + t + "}")
        for k in range(8):
            u = x - 2.1 + 0.6 * k
            proton(c, u, 6.35, 0.14)
            c.segment((u - 0.12, 3.35), (u + 0.12, 3.35), color=ELECTRON, width=1.8)
    wall(c, 1.1, 5.7, 3.8, 5.9, 0.13)
    rect(c, 7.9, 3.65, 12.5, 6.05, tint(WATER, 0.93), GREY, 0.8)
    c.path([(10.4, 6.05), (9.9, 5.1), (10.35, 5.0), (9.75, 3.65)], color="#CA8A04", width=2.6)
    say(c, 11.35, 4.85, "a spark")
    c.arrow((6.8, 4.95), (6.8, 6.02), width=1.0)
    c.arrow((6.8, 4.7), (6.8, 3.68), width=1.0)
    rect(c, 6.35, 4.62, 7.25, 5.05, "white")
    say(c, 6.8, 4.83, "5 nm")
    s = 4.6 / 160
    rect(c, 1.1, 1.75, 1.1 + 160 * s, 2.35, tint(ELECTRON, 0.6), ELECTRON, 1.1)
    rect(c, 7.9, 1.75, 7.9 + 15 * s, 2.35, tint(ELECTRON, 0.6), ELECTRON, 1.1)
    say(c, 3.4, 2.05, "160 mV")
    say(c, 8.5, 2.05, "15 mV", "right")
    say(c, 3.4, 1.2, "it holds")
    say(c, 10.2, 1.2, "more than this, and it breaks down")
    say(c, 6.8, 0.4, "32 million and 3 million volts for a metre", color="mutedtext")
