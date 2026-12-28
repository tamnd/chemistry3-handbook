"""E3, Chapter 7, fig:oil-check-lag. Three curves of oxygen taken up. Invented data."""

import math

from _e3_07 import COMPUTED, FAT, FULL, RAD, dot, figure, graph, knee, math, page, words


@figure("e3-07-check-find-the-lag", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Three curves of oxygen taken up against days from 0 to 60, with open rings. A rises evenly. B stays near zero until "
            "about day 30 and then rises steeply. C rises fast at the start and gets slower. The data are invented.")
def find_the_lag(c):
    page(c, FULL, 2.7)
    f = graph(c, (0, 63), (0, 42), (1.3, 1.3, 11.6, 5.8), [0, 10, 20, 30, 40, 50, 60], [0, 10, 20, 30, 40], "time in days", "oxygen taken up in mmol/kg")
    curves = {"A": (lambda t: 0.4 * t, FAT), "B": (lambda t: knee(t, 30, 0.04, 1.2, 1.3), RAD), "C": (lambda t: 33 * (1 - math.exp(-t / 14)), COMPUTED)}
    for name, (g, color) in curves.items():
        f.trace([t / 2 for t in range(121)], [g(t / 2) for t in range(121)], color=color, width=1.8)
        for t in range(0, 61, 10):
            dot(c, f.P((t, g(t))), "open", color)
        words(c, 11.95, f.P((60, g(60)))[1], rf"\textbf{{{name}}}", color=color)
    words(c, 13.3, 5.95, "invented", pos="left", color="mutedtext")
