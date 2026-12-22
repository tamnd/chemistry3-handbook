"""F1, Chapter 3, fig:bal-ratio-line. All solutions of the propane table lie on one line through zero."""

from _f1_03 import FLAME, GREEN, RED, check

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

for k in (1, 2, 3):
    check(FLAME, (-k, -5 * k, 3 * k, 4 * k), ("C", "H", "O"))


@figure("f1-03-ratio-line", size=(FULL, 2.5), kind="graph",
        alt="A graph of the oxygen molecules used against the propane molecules used. A straight line goes from zero through 1 and 5, 2 and 10, 3 and 15. "
            "A small dot lies at one half and 2.5. A cross at 1 and 4 lies below the line and is not balanced.")
def ratio_line(c):
    f = pl.Frame(c, (0, 3.4), (0, 17), box=(0, 0, 10.5, 6.9))
    f.axes(r"\mathrm{C_3H_8}", r"\mathrm{O_2}", "", "", xticks=(0, 1, 2, 3), yticks=(0, 5, 10, 15), over=0.25)
    c.segment(f(0, 0), f(3.4, 17), color=GREEN, width=1.7)
    for k in (1, 2, 3):
        c.circle(f(k, 5 * k), 0.17, fill="ink", color="ink")
        c.label(f(k, 5 * k), f"({-k},\\,{-5 * k},\\,{3 * k},\\,{4 * k})", pos="below right", gap=7)
    c.circle(f(0.5, 2.5), 0.15, fill="white", color="ink", width=1.1)
    c.text(f(0.5, 2.5), "a half", pos="above left", gap=5)
    p = f(1.0, 4.0)
    for s in (1, -1):
        c.segment((p[0] - 0.17, p[1] - 0.17 * s), (p[0] + 0.17, p[1] + 0.17 * s), color=RED, width=1.4)
    c.text(p, "the guess with 4", pos="below right", gap=13, color=RED)
    c.view(-1.1, 17.0, -1.1, 7.8)
