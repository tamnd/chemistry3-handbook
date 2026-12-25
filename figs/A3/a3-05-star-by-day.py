"""A3, Chapter 5, fig:glw-star. One star in a dark sky and in a bright one, a model."""

import random

from _a3_05 import ANALYTE, FULL, GREY, bell, cos, page, pi, rect, sin, words

from chb.figlib import figure


@figure("a3-05-star-by-day", size=(FULL, 3.1), kind="drawing",
        alt="Two pictures of a sky with a strip under each that shows how much light comes from each place. Left, night: a "
            "dark sky with one bright star, and a flat line near zero with one sharp peak. Right, day: a light sky, and a "
            "high line that trembles. The same star is there, but its peak is no higher than the trembling.")
def fig(c):
    page(c, FULL, 3.1)
    rnd = random.Random(5)
    for x0, name, sky, base in ((0.7, "at midnight", "#1E293B", 0.0), (7.2, "at noon", "#7DB7E8", 1.45)):
        rect(c, x0, 4.1, x0 + 5.6, 7.1, color=GREY, fill=sky, k=0.0 if base == 0 else 0.35)
        words(c, x0 + 2.8, 7.45, name)
        x, y = x0 + 3.6, 5.8
        if base == 0:
            for i in range(4):
                c.segment((x - 0.2 * cos(i * pi / 4), y - 0.2 * sin(i * pi / 4)), (x + 0.2 * cos(i * pi / 4), y + 0.2 * sin(i * pi / 4)), color="white", width=1.0)
            c.circle((x, y), 0.07, color="white", fill="white")
        else:
            c.circle((x, y), 0.3, color="ink", width=0.8, dash="dashed")
            words(c, x - 0.45, y, "it is there", pos="left")
        c.arrow((x0, 1.2), (x0, 3.65), color="ink", width=0.9)
        c.segment((x0, 1.2), (x0 + 5.6, 1.2), color="ink", width=0.9)
        p = []
        for i in range(225):
            t = 0.025 * i
            star = 0.55 * bell(t, 3.6, 0.05)
            p.append((x0 + t, 1.2 + base + star + (0.17 * rnd.gauss(0, 1) if base else 0.012 * rnd.gauss(0, 1) + 0.02)))
        c.path(p, color=ANALYTE if base == 0 else GREY, width=1.1)
        words(c, x0 + 2.8, 0.75, "place in the sky")
        words(c, x0 + 0.12, 3.6, "light, a model", pos="right", color="mutedtext")
