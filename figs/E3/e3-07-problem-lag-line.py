"""E3, Chapter 7, fig:oil-problem-lag. The lag of one oil with six amounts of an antioxidant. Invented data."""

from _e3_07 import COMPUTED, FULL, dot, figure, graph, page, words


@figure("e3-07-problem-lag-line", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Six open rings of the lag in days against the antioxidant in mmol per litre. Five of them, from 0.2 to 1.0, lie on a "
            "line up to 14 days. The sixth, at 2.0, is at 21 days. The data are invented.")
def lag_line(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 2.2), (0, 32), (1.4, 1.3, 12.6, 5.5), [0, 0.5, 1, 1.5, 2], [0, 10, 20, 30], "antioxidant in mmol/L", "lag in days")
    for x, y in zip((0.2, 0.4, 0.6, 0.8, 1.0, 2.0), (3.1, 5.9, 8.8, 11.7, 14.4, 21), strict=True):
        dot(c, f.P((x, y)), "open", COMPUTED, 0.11)
    words(c, 13.2, 6.1, "invented", pos="left", color="mutedtext")
