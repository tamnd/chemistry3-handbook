"""E3, Chapter 11, fig:hur-problem-read-z. The line of a made-up microbe."""

from _e3_11 import COMPUTED, FULL, dot, figure, graph, page, words


@figure("e3-11-problem-read-z", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="D in minutes on a scale with powers of ten against the temperature from 54 to 70 degrees. Open rings lie on a straight line "
            "that passes 100 minutes at 54, 10 minutes at 60 and 1 minute at 66 degrees. Invented data.")
def read_z(c):
    page(c, FULL, 2.6)
    f = graph(c, (54, 70), (-1, 2), (1.4, 1.3, 11.6, 5.6), list(range(54, 71, 2)), [-1, 0, 1, 2], "temperature in °C", "$D$ in minutes", yl=["0.1", "1", "10", "100"])
    f.trace([54, 69], [2, -0.5], COMPUTED, 1.6)
    for k in range(8):
        dot(c, f.P((54 + 2 * k, 2 - k / 3)), "open", COMPUTED)
    words(c, 13.3, 5.9, "invented", pos="left", color="mutedtext")
