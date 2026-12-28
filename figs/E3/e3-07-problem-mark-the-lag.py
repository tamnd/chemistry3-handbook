"""E3, Chapter 7, fig:oil-problem-mark. The oxygen taken up by an oil on nine days. Invented data."""

from _e3_07 import FULL, RAD, dot, figure, graph, page, words


@figure("e3-07-problem-mark-the-lag", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Nine open rings of oxygen taken up against days from 0 to 80. The first five rise evenly from 0 to 1.6, the sixth is "
            "at 3.0, and the last three rise steeply to 13, 25 and 37 mmol per kilogram. The data are invented.")
def mark(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 84), (0, 42), (1.4, 1.3, 12.6, 5.5), [0, 10, 20, 30, 40, 50, 60, 70, 80], [0, 10, 20, 30, 40], "time in days", "oxygen taken up in mmol/kg")
    for t, y in zip(range(0, 81, 10), (0, 0.4, 0.8, 1.2, 1.6, 3.0, 13, 25, 37), strict=True):
        dot(c, f.P((t, y)), "open", RAD, 0.11)
    words(c, 13.2, 6.1, "invented", pos="left", color="mutedtext")
