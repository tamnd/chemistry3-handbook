"""P4, Chapter 15, fig:clo-problem-new-table. Four invented tables as four small graphs."""

from _p4_15 import BACK, FORMED, FULL, USED, frame, page, rings

from chb.figlib import figure


@figure("p4-15-problem-new-table",
        size=(FULL, 3.5),
        aspect="auto",
        kind="graph",
        alt="Four small graphs, all invented. (a) The rate against X2 at 1, 4 and 9 millimoles per litre: 2.0, 4.1 and 5.9. (b) The"
        " rate against Y2 at 5, 10 and 20: 1.02, 2.0 and 3.9. (c) The wait against Q at 0.10, 0.20 and 0.40 micromoles per "
        "litre: 50, 98 and 205 seconds. (d) The rate against the temperature at 500, 520, 540 and 560 kelvins: 2.0, 6.4, 19 and"
        " 51.")
def problem_new_table(c):
    page(c, FULL, 3.5)
    panels = (
        (
            (1.5, 5.45, 5.6, 8.1),
            (0, 10),
            (0, 8),
            "[\\mathrm{X_2}]",
            "r",
            "",
            "",
            (0, 5, 10),
            (0, 4, 8),
            (1, 4, 9),
            (2.0, 4.1, 5.9),
            "(a)",
            USED,
        ),
        (
            (8.2, 5.45, 12.3, 8.1),
            (0, 20),
            (0, 4),
            "[\\mathrm{Y_2}]",
            "r",
            "",
            "",
            (0, 10, 20),
            (0, 2, 4),
            (5, 10, 20),
            (1.02, 2.0, 3.9),
            "(b)",
            USED,
        ),
        (
            (1.5, 1.0, 5.6, 3.65),
            (0, 0.4),
            (0, 220),
            "[\\mathrm{Q}]",
            "\\text{wait}",
            "",
            "s",
            (0, 0.2, 0.4),
            (0, 100, 200),
            (0.1, 0.2, 0.4),
            (50, 98, 205),
            "(c)",
            BACK,
        ),
        (
            (8.2, 1.0, 12.3, 3.65),
            (500, 560),
            (0, 60),
            "T",
            "r",
            "K",
            "",
            (500, 530, 560),
            (0, 30, 60),
            (500, 520, 540, 560),
            (2.0, 6.4, 19, 51),
            "(d)",
            FORMED,
        ),
    )
    for box, xr, yr, xn, yn, xu, yu, xt, yt, xs, ys, name, col in panels:
        f = frame(c, xr, yr, box)
        f.axes(xn, yn, xu, yu, xticks=xt, yticks=yt, over=0.18)
        c.path(f.pts(xs, ys), color=col, width=1.2)
        rings(c, f, xs, ys, color=col, r=2.4)
        c.text((box[0] + 0.25, box[3] - 0.35), name, pos="right", gap=0, color="muted")
    c.text((6.73, 0.15), "invented; $r$ in µmol/(L s), X$_2$ and Y$_2$ in mmol/L, Q in µmol/L", pos="center", color="muted")
