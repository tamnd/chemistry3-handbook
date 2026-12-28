"""M3, Chapter 9, fig:lum-years. The loss of glass fibres over the years."""

import math

from _m3_09 import FILL, PULL, STEEL, dot, page, plot, ring, words

from chb.figlib import FULL, figure

H = 3.05
# nobelphysics2009background: 1,000 before 1966, the goal of 20, below 20 in 1970, 4 a few years later. petrovich2025: 0.154 in 1985, 0.1396 in 2024, 0.091 for the hollow core.


@figure("m3-09-loss-by-year", size=(FULL, H), aspect="auto", kind="graph",
        alt="The loss of glass fibres in decibels per kilometre on a scale of powers of ten, against the year from 1960 to 2030. It is about 1,000 before 1966, below 20 in 1970, 4 a few years later, 0.154 in 1985, "
            "0.140 in 2024, and 0.091 in 2025 for a fibre with a hollow core. An open ring marks the goal of 20 from 1966.")
def years(c):
    page(c, FULL, H)
    box = (1.6, 1.25, 12.6, 6.5)

    def show(v):
        return ("0.01", "0.1", "1", "10", "100", "1,000")[v + 2]

    at = plot(c, box, (1960, 2030), (-1.6, 3.4), range(1960, 2031, 10), (-1, 0, 1, 2, 3), "year", "loss in dB/km", grid=True, ytick=show)
    say = {(1965, 1000): ("1,000: glass before 1966", 0.25, 0.3), (1970, 20): ("below 20, in 1970", 0.3, 0.12), (1973.5, 4): ("4, a few years later", 0.3, 0.1),
           (1985, 0.154): ("0.154, in 1985", 1.25, 0.4), (2024, 0.1396): ("0.140, in 2024", -0.4, 0.45), (2025, 0.091): ("0.091, hollow core, 2025", -0.35, -0.42)}
    pts = []
    for (u, v), (word, dx, dy) in say.items():
        x, y = at(u, math.log10(v))
        dot(c, x, y, r=0.1, colour=PULL if v == 0.091 else "ink")
        if v != 0.091:
            pts.append((x, y))
        words(c, x + dx, y + dy, word, pos="right" if u < 1980 else "center" if u == 1985 else "left", gap=0, colour=PULL if v == 0.091 else "ink")
    c.path(pts, color=STEEL, width=1.2, dash="dashed", layer=FILL)
    x, y = at(1966, math.log10(20))
    ring(c, x, y, r=0.12)
    words(c, x + 0.35, y - 1.5, "the goal of 1966", pos="center", gap=0)
    c.segment((x, y - 0.17), (x + 0.2, y - 1.25), color="muted", width=0.6)
