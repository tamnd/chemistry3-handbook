"""P2, Chapter 13, fig:sea-shell-loss. How much of the shell of living sea butterflies was gone after 14 days (bednarsek2014, table 2)."""

from _p2_13 import ACID, SHELL, tint

from chb.figlib import FULL, figure
from chb.figlib import physics as pl

LOSS = (("1.5", 1.8, 3.1), ("1", 7.0, 3.7), ("0.8", 17.1, 3.0))


@figure("p2-13-shell-loss", size=(FULL, 2.2), kind="graph", aspect="auto",
        alt="Three columns with error bars, the part of the shell lost in 14 days. Saturation near 1.5: 1.8 percent with an error of 3.1. "
            "Near 1: 7.0 with 3.7. Near 0.8: 17.1 with 3.0.")
def shell_loss(c):
    f = pl.Frame(c, (0, 3), (-2, 22), box=(1.2, 0.5, 9.5, 4.0))
    f.axes("", "\\text{shell lost}", yunit="\\%", xticks=(), yticks=(0, 5, 10, 15, 20))
    for i, (om, v, e) in enumerate(LOSS):
        a, b = f(i + 0.25, 0), f(i + 0.75, v)
        c.path([a, (b[0], a[1]), b, (a[0], b[1])], closed=True, width=0.6, fill=tint(SHELL if i < 2 else ACID, 0.5))
        x = i + 0.5
        for q, w in ((v - e, v + e),):
            c.segment(f(x, q), f(x, w), width=1.0)
            for end in (q, w):
                c.segment(f(x - 0.05, end), f(x + 0.05, end), width=1.0)
        c.label((f(x, 0)[0], 0.15), f"\\Omega \\approx {om}", pos="center")
        c.text(f(x + 0.29, v / 2 + 0.4), f"{v:.1f}\\%", pos="right", gap=0)
    c.segment(f(0, 0), f(3, 0), width=0.6)
