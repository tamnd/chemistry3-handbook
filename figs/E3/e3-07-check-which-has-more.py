"""E3, Chapter 7, fig:oil-check-more. One oil with three amounts of an antioxidant. Invented data."""

from _e3_07 import COMPUTED, FULL, GUARD, RAD, dot, figure, graph, knee, page, words


@figure("e3-07-check-which-has-more", size=(FULL, 2.55), aspect="auto", kind="graph",
        alt="Three curves with open rings against days. A leaves the bottom at day 10, B at day 20 and C at day 30. After that all "
            "three rise equally steeply. The data are invented.")
def which_has_more(c):
    page(c, FULL, 2.55)
    f = graph(c, (0, 48), (0, 42), (1.3, 1.3, 12.0, 5.4), [0, 10, 20, 30, 40], [0, 10, 20, 30, 40], "time in days", "hydroperoxide in mmol/kg")
    for name, start, color in (("A", 10, RAD), ("B", 20, COMPUTED), ("C", 30, GUARD)):
        xs = [k / 5 for k in range(5 * (start + 15) + 1)]
        f.trace(xs, [knee(t, start, 0.05, 2.5, 0.5) for t in xs], color, 1.8)
        for t in (*range(0, start + 1, 5), start + 5, start + 10, start + 15):
            dot(c, f.P((t, knee(t, start, 0.05, 2.5, 0.5))), "open", color)
        p = f.P((start + 15, 40.0))
        words(c, p[0] + 0.45, p[1] - 0.1, rf"\textbf{{{name}}}", color=color)
    words(c, 13.3, 6.0, "invented", pos="left", color="mutedtext")
