"""T2, Chapter 7, fig:hxr-check-which-direction. Four pairs of lines, two of them impossible."""

from _t2_07 import FULL, figure, graph, lines, page, profile, words


@figure("t2-07-check-which-direction", size=(FULL, 3.4), kind="graph",
        alt="Four small graphs. A: two falling lines, the hot one always above. B: a falling hot line and a rising cold line that cross. "
            "C: a falling hot line and a rising cold line that come close and do not cross. D: two falling lines of different slope, with the cold one above the hot one at the left end.")
def views(c):
    page(c, FULL, 3.4)
    n = 60
    a = profile(80, 10, 1.0, 1.3, 1.6, True, n)
    cc = profile(80, 10, 1.0, 1.0, 1.4, False, n)
    b = [(i / n, 80 - 50 * i / n, 10 + 55 * i / n) for i in range(n + 1)]
    d = [(i / n, 62 - 22 * i / n, 74 - 62 * i / n) for i in range(n + 1)]
    for k, (name, pts, against) in enumerate((("A", a, True), ("B", b, False), ("C", cc, False), ("D", d, True))):
        x, y = 0.9 + 6.7 * (k % 2), 4.9 - 4.05 * (k // 2)
        g = graph(c, (x, y, x + 5.2, y + 2.7), (0, 1), (0, 90), [], [], "", "")
        lines(c, g, pts, against, at=(0.2, 0.75))
        words(c, x + 0.35, y + 3.05, name)
    words(c, 6.8, 0.35, "red: hot stream, blue: cold stream; upwards the temperature, to the right the wall", colour="mutedtext")
