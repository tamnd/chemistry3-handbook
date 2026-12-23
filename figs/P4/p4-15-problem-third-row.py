"""P4, Chapter 15, fig:clo-problem-third-row. Twelve invented glasses in three rows."""

from _p4_15 import FORMED, FULL, GREY, USED, frame, lines, math, page, rings

from chb.figlib import figure


@figure("p4-15-problem-third-row",
        size=(FULL, 2.4),
        aspect="auto",
        kind="graph",
        alt="A graph with three columns of rings and the wait as a multiple of the mean of row A on a logarithmic axis. Row A, "
        "around 1. Row B, five times less peroxide: 2.9, 3.2, 3.0, 2.8. Row C, half the iodide: 2.8, 3.1, 3.3, 2.9. Invented.")
def problem_third_row(c):
    page(c, FULL, 2.4)
    lg = math.log10
    f = frame(c, (0, 3), (lg(0.7), lg(6)), (1.6, 1.35, 9.2, 5.3))
    yt = (1, 2, 3, 5)
    f.axes("", "\\text{wait}", "", "", xticks=(), yticks=[lg(v) for v in yt], yticklabels=[str(v) for v in yt])
    for k, (name, words, v, col) in enumerate(
        (
            ("A", "first", (0.97, 1.04, 1.01, 0.98), GREY),
            ("B", "1/5 peroxide", (2.9, 3.2, 3.0, 2.8), USED),
            ("C", "1/2 iodide", (2.8, 3.1, 3.3, 2.9), FORMED),
        )
    ):
        rings(c, f, [k + 0.35 + 0.1 * i for i in range(4)], [lg(w) for w in v], color=col, r=2.5)
        c.text(f(k + 0.5, lg(0.7)) - (0, 0.4), name, pos="center", color=col)
        c.text(f(k + 0.5, lg(0.7)) - (0, 0.92), words, pos="center", color=col)
    lines(c, 9.9, 4.6, "wait, as a multiple", "of the mean of A", "(invented)", color="muted", step=0.5)
    lines(c, 9.9, 2.6, "B/A 2.9  3.2  3.0  2.8", color=USED, step=0.5)
    lines(c, 9.9, 1.9, "C/A 2.8  3.1  3.3  2.9", color=FORMED, step=0.5)
