"""P5, Chapter 6, fig:nmd-umbrella. The two places of the nitrogen atom, four levels, and the two lines between them."""

import math

from _p5 import GREY, SHAKE, page, says

from chb.figlib import figure

LEVELS = (0.0, 0.79, 932.5, 968.3)       # cm-1, measured
assert round(LEVELS[2] - LEVELS[1], 1) == 931.7 and round(LEVELS[3] - LEVELS[2], 1) == 35.8


@figure("p5-06-umbrella-of-ammonia", size=(5.3, 3.1), kind="drawing",
        alt="A curve with two equal valleys and a hill between them. In each valley stands a small umbrella of ammonia, once with the nitrogen above the three hydrogen atoms and once with it under them. Low in both valleys lie two levels 0.79 apart, higher up two levels 36 apart. One arrow goes from the lowest level to the highest, 968.3, and one from the second level to the third, 931.7.")
def umbrella(c):
    page(c, 5.3, 3.1)
    mid, half = 4.1, 1.75
    curve = [(mid + half * 1.75 * k / 60, 2.0 + 3.6 * ((1.75 * k / 60) ** 2 - 1) ** 2) for k in range(-60, 61)]
    c.path([p for p in curve if p[1] < 6.9], color="ink", width=1.4)
    lows, highs = (2.55, 2.75), (4.35, 4.95)
    for y in (*lows, *highs):
        c.segment((1.25, y), (6.95, y), color=SHAKE, width=1.4)
    for x, up in ((2.35, 1), (5.85, -1)):
        y = 1.05
        c.segment((x - 0.62, y - 0.25 * up), (x, y + 0.2 * up), color=GREY, width=1.6)
        c.segment((x + 0.62, y - 0.25 * up), (x, y + 0.2 * up), color=GREY, width=1.6)
        c.segment((x, y - 0.38 * up), (x, y + 0.2 * up), color=GREY, width=1.6)
        for dx, dy in ((-0.62, -0.25), (0.62, -0.25), (0.0, -0.38)):
            c.circle((x + dx, y + dy * up), 0.13, color="ink", width=0.7, fill="white", layer=3)
        c.circle((x, y + 0.2 * up), 0.21, color="ink", width=0.7, fill="#C9D4F5", layer=3)
        c.text((x, y + 0.2 * up), "N", size="small")
    c.text((mid, 1.05), r"\strut turns over", size="small", color="mutedtext")
    for ys, words in ((lows, "0.79 apart"), (highs, "36 apart")):
        c.text((7.1, sum(ys) / 2), r"\strut " + words, pos="right", size="small", gap=0)
    for x, a, b, words in ((9.75, lows[0], highs[1], "968.3"), (11.6, lows[1], highs[0], "931.7")):
        c.segment((x - 0.6, a), (x + 0.6, a), color=SHAKE, width=1.4)
        c.segment((x - 0.6, b), (x + 0.6, b), color=SHAKE, width=1.4)
        c.arrow((x, a), (x, b), width=1.3)
        c.text((x, (a + b) / 2), r"\strut " + words, pos="right", size="small", gap=3)
    c.text((10.7, 5.75), r"\strut two lines", size="small")
    c.text((mid, 7.35), r"\strut place of the N atom, from one side to the other", size="small")
    says(c, 13.2, 0.3, "drawn by hand, the numbers are measured, in cm$^{-1}$")
    assert math.isclose(curve[60][0], mid)
