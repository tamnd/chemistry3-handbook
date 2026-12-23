"""P4, Chapter 7, fig:hit-check-path. Three boxes for the check question: 40, 4 and 20 molecules."""

from _p4_07 import FULL, INK, ONE, ball, crowd, label, page

from chb.figlib import figure

H = 1.95


@figure("p4-07-check-free-path", size=(FULL, H), kind="particles",
        alt="Three boxes of the same size. Box 1 holds forty molecules, box 2 holds four and box 3 holds twenty.")
def check_free_path(c):
    page(c, FULL, H)
    for i, n in enumerate((40, 4, 20)):
        x = 0.75 + 4.35 * i
        c.rounded_rect(x, 0.35, x + 3.5, 3.85, 0.06, color=INK, width=1.0)
        for u, v in crowd(n, (x + 0.05, 0.4, x + 3.45, 3.8), 0.1, 3 + i, 0.12):
            ball(c, u, v, 0.1, ONE, 0.3, 0.5)
        label(c, x + 1.75, 4.3, f"box {i + 1}", INK, "center", size="")
