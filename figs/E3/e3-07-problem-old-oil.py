"""E3, Chapter 7, fig:oil-problem-old. The two numbers of four samples of one oil. Invented data."""

from _e3_07 import FULL, LATE, RAD, figure, graph, page, words


@figure("e3-07-problem-old-oil", size=(FULL, 2.6), aspect="auto", kind="graph",
        alt="Pairs of bars for four samples. The peroxide values are 38, 9, 4 and 18 for A, B, C and D. The anisidine values are "
            "14, 41, 1 and 3. The data are invented.")
def old(c):
    page(c, FULL, 2.6)
    f = graph(c, (0, 4), (0, 45), (1.2, 1.0, 12.8, 5.2), [], [0, 10, 20, 30, 40])
    for k, (name, a, b) in enumerate((("A", 38, 14), ("B", 9, 41), ("C", 4, 1), ("D", 18, 3))):
        for dx, v, color in ((-0.17, a, RAD), (0.17, b, LATE)):
            p, q = f.P((k + 0.5 + dx - 0.15, 0)), f.P((k + 0.5 + dx + 0.15, v))
            c.polygon([p, (q[0], p[1]), q, (p[0], q[1])], fill="white", color=color, width=1.6)
            words(c, (p[0] + q[0]) / 2, q[1] + 0.27, str(v), color=color)
        words(c, f.P((k + 0.5, 0))[0], 0.55, rf"\textbf{{{name}}}")
    for x, color, name in ((1.4, RAD, "peroxide value in meq/kg"), (6.6, LATE, "anisidine value")):
        c.polygon([(x, 5.95), (x + 0.4, 5.95), (x + 0.4, 6.25), (x, 6.25)], fill="white", color=color, width=1.6)
        words(c, x + 0.55, 6.1, name, pos="right")
    words(c, 13.3, 6.1, "invented", pos="left", color="mutedtext")
