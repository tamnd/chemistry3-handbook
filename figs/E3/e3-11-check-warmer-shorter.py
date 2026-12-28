"""E3, Chapter 11, fig:hur-check-warmer. Three treatments. Invented numbers."""

from _e3_11 import FULL, INK, dashed, dot, figure, graph, math, page, words


@figure("e3-11-check-warmer-shorter", size=(FULL, 2.4), aspect="auto", kind="graph",
        alt="Time in minutes on a scale with powers of ten against the temperature. Three open rings: P is 40 minutes at 60 degrees, Q is "
            "3 minutes at 70 degrees, R is half a minute at 80 degrees. Invented numbers.")
def warmer(c):
    page(c, FULL, 2.4)
    f = graph(c, (55, 85), (-1, 2), (1.4, 1.3, 11.6, 5.2), [55, 60, 65, 70, 75, 80, 85], [-1, 0, 1, 2], "temperature in °C", "time in minutes", yl=["0.1", "1", "10", "100"])
    for name, t, d, said in (("P", 60, 40, "40 min"), ("Q", 70, 3, "3 min"), ("R", 80, 0.5, "0.5 min")):
        x, y = f.P((t, math.log10(d)))
        dashed(c, (x, y), (x, 1.3))
        dot(c, (x, y), "open", INK, 0.11)
        words(c, x + 0.2, y + 0.3, rf"\textbf{{{name}}}, {said}", pos="right")
    words(c, 13.3, 5.5, "invented", pos="left", color="mutedtext")
