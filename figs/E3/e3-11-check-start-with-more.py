"""E3, Chapter 11, fig:hur-check-start. Two lines with the same slope. Invented data."""

from _e3_11 import COMPUTED, FULL, SUGAR, dot, figure, graph, page, tens, words


@figure("e3-11-check-start-with-more", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Living cells against time from 0 to 24 minutes on a scale with powers of ten. Line A starts at a hundred thousand and reaches "
            "ten after 16 minutes. Line B starts at a million and reaches ten after 20 minutes. Both lines are parallel. Invented data.")
def start(c):
    page(c, FULL, 2.6)
    ticks, names = tens(0, 6)
    f = graph(c, (0, 24), (0, 6), (1.5, 1.3, 12.3, 5.6), [0, 4, 8, 12, 16, 20, 24], ticks, "time in minutes", "living cells in a gram", yl=names)
    for name, top, color in (("A", 5, COMPUTED), ("B", 6, SUGAR)):
        f.trace([0, 4 * top], [top, 0], color, 1.8)
        for k in range(top + 1):
            dot(c, f.P((4 * k, top - k)), "open", color)
        x, y = f.P((6, top - 1.5))
        words(c, x + (0.35 if name == "B" else -0.35), y + (0.2 if name == "B" else -0.2), rf"\textbf{{{name}}}", color=color)
    words(c, 13.3, 5.9, "invented", pos="left", color="mutedtext")
