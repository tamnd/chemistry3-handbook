"""E1, Chapter 10, fig:glu-tape-flows. The same tangle on a slow and on a fast pull."""

import math

from _e1_10 import CHAIN, GLUE, GLUE_EDGE, area, felt, ground, hills, page, words

from chb.figlib import FULL, MAIN, figure


@figure("e1-10-tape-flows", size=(FULL, 2.35), kind="particles",
        alt="Two pictures of a yellow layer with wound chains between a flat tape above and a rough ground below. Left, hours: the layer fills each valley of the ground, and the chains lie loose. "
            "Right, a moment: the tape is pulled up, the layer has a waist, its chains are drawn long from the ground to the tape, and red rings mark three knots.")
def flows(c):
    page(c, FULL, 2.35)
    x0, x1 = 0.2, 6.3
    line = hills(x0, x1, 1.85, 0.25, seed=5, waves=4)
    top = 4.0
    area(c, [*line, (x1, top), (x0, top)], GLUE)
    ground(c, line, 1.15)
    area(c, [(x0, top), (x1, top), (x1, top + 0.3), (x0, top + 0.3)], "white", "ink", 0.9, MAIN)

    def low(x):
        return min(line, key=lambda q: abs(q[0] - x))[1]
    felt(c, x0, 1.5, x1, top, 9, 3, 34, 0.32, inside=lambda x, y: x0 + 0.1 < x < x1 - 0.1 and low(x) + 0.1 < y < top - 0.1)
    words(c, (x0 + x1) / 2, 4.85, "the tape has time")
    words(c, (x0 + x1) / 2, 0.55, "it flows into the valleys")
    x0, x1 = 7.2, 13.3
    line = hills(x0, x1, 1.85, 0.25, seed=5, waves=4)
    top = 4.6

    def waist(y):
        return 0.55 * max(0.0, 1 - ((y - 3.2) / 1.4) ** 2)
    ys = [1.85 + (top - 1.85) * k / 20 for k in range(21)]
    area(c, [*line, *((x1 - waist(y), y) for y in ys), *((x0 + waist(y), y) for y in ys[::-1])], GLUE, GLUE_EDGE, 0.7)
    ground(c, line, 1.15)
    area(c, [(x0, top), (x1, top), (x1, top + 0.3), (x0, top + 0.3)], "white", "ink", 0.9, MAIN)
    mid = (x0 + x1) / 2
    for k in range(5):
        a = x0 + 0.65 + 1.2 * k
        foot, n = low(a) + 0.15, 48
        for s in (-1, 1):                               # two chains that wind round each other and cross three times
            pts = []
            for i in range(n + 1):
                y = foot + (top - 0.15 - foot) * i / n
                x = mid + (a - mid) * (1 - waist(y) / 3.05) + 0.24 * s * math.cos(3 * math.pi * i / n + 0.25 * k)
                pts.append((x, y))
            c.path(pts, color=CHAIN, width=1.1)
        if k in (1, 2, 3):
            y = foot + (top - 0.15 - foot) * (0.5 - 0.25 * k / (3 * math.pi))
            c.circle((mid + (a - mid) * (1 - waist(y) / 3.05), y), 0.2, color="#B91C1C", width=1.5)
    c.arrow((mid, top + 0.35), (mid, top + 0.95), color="ink", width=1.6)
    words(c, mid + 0.35, 5.25, "a fast pull", pos="right")
    words(c, mid, 0.55, "the knots hold")
