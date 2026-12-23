"""F3, Chapter 9, fig:fit-many-lines. Thirty simulated clocks with the same truth, each with its best line, and all slopes."""

import math

import numpy as np
from _f3_09 import HAND, HAND_X, LINE, READ, fit, frame, near, straight, tint

from chb.figlib import FULL, figure

A, B, U = -7.0, 1.45, 8.6             # the truth of the simulated world
rng = np.random.default_rng(9)
LINES = []
for _ in range(1000):
    y = [A + B * x + e for x, e in zip(HAND_X, rng.normal(0, U, 5), strict=True)]
    g = fit(HAND_X, [round(v, 6) for v in y])
    LINES.append((g.a, g.b))
SLOPES = [b for _, b in LINES]
EXACT = U / math.sqrt(HAND.sxx)       # der:fit-slope-error
assert near(EXACT, 0.087, 3) and abs(np.std(SLOPES) / EXACT - 1) < 0.05 and abs(np.mean(SLOPES) - B) < 4 * EXACT / math.sqrt(1000)
INSIDE = sum(abs(b - B) <= EXACT for b in SLOPES)
assert abs(INSIDE - 683) < 45         # 68.3 percent of a bell, with three times its scatter
print("inside", INSIDE, "sd", np.std(SLOPES))
WIDTH = 0.05
COUNT = [sum(1.15 + k * WIDTH <= b < 1.20 + k * WIDTH for b in SLOPES) for k in range(12)]


@figure("f3-09-many-lines", size=(FULL, 2.6), panels=2, cols=2, kind="graph",
        alt="Simulated. Left: thirty thin lines, each the best line of one simulated set of five points. They lie close "
            "together at the mean of x and spread to both sides, like a bow tie. Right: a histogram of the slopes of a "
            "thousand such lines. It has the shape of a bell around 1.45, and a bar shows the width 0.087 to each side.")
def many_lines(c, h):
    f = frame(c, (0, 185), (-30, 280), (0, 0, 6.0, 4.6), x="x", y="y", xticks=(0, 40, 80, 120, 160), yticks=(0, 100, 200), xat=-30)
    for a, b in LINES[:30]:
        straight(f, a, b, 0, 183, width=0.5)
    c.segment(f(HAND.xm, -30), f(HAND.xm, 126), color="muted", width=0.7, dash="dashed")
    c.caption = "thirty lines"
    g = frame(h, (1.15, 1.75), (0, 260), (0, 0, 6.0, 4.6), x="B", y=r"\mathrm{lines}", xticks=(1.2, 1.3, 1.4, 1.5, 1.6, 1.7), yticks=(0, 100, 200))
    for k, n in enumerate(COUNT):
        x = 1.15 + k * WIDTH
        if n:
            h.polygon([g(x, 0), g(x + WIDTH, 0), g(x + WIDTH, n), g(x, n)], fill=tint(READ, 0.45), color=READ, width=0.7)
    y = 244
    h.segment(g(B - EXACT, y), g(B + EXACT, y), color=LINE, width=1.4)
    for s in (-1, 1):
        h.tick(g(B + s * EXACT, y), (0, 1), length=6, color=LINE, width=1.2)
    h.label(g(B + EXACT, y), r"\pm 0.087", pos="right", color=LINE, gap=4)
    h.caption = "slopes of 1000 lines"
