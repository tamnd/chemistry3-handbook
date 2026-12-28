"""E3, Chapter 11, fig:hur-problem-two-curves. A straight line and a line with a shoulder. Invented data."""

from _e3_11 import COMPUTED, FULL, SUGAR, dot, figure, graph, page, tens, words


@figure("e3-11-problem-two-curves", size=(FULL, 2.7), aspect="auto", kind="graph",
        alt="Living cells on a scale with powers of ten against time from 0 to 10 minutes, open rings. A falls on a straight line from "
            "a million to ten. B stays near a million for 2 minutes, then bends and falls more steeply, and is at twenty after 10 minutes.")
def two_curves(c):
    page(c, FULL, 2.7)
    ticks, names = tens(0, 6)
    f = graph(c, (0, 10), (0, 6.3), (1.5, 1.3, 11.6, 5.8), [0, 2, 4, 6, 8, 10], ticks, "time in minutes", "living cells in a millilitre", yl=names)
    for name, ys, color in (("A", (6, 5, 4, 3, 2, 1), COMPUTED), ("B", (6, 5.9, 5.2, 4.0, 2.7, 1.3), SUGAR)):
        f.trace([0, 2, 4, 6, 8, 10], ys, color, 1.6)
        for k, y in enumerate(ys):
            dot(c, f.P((2 * k, y)), "open", color)
        x, y = f.P((4, ys[2]))
        words(c, x + (0.35 if name == "B" else -0.35), y + (0.25 if name == "B" else -0.25), rf"\textbf{{{name}}}", color=color)
    words(c, 13.3, 6.1, "invented", pos="left", color="mutedtext")
