"""P1, Chapter 14, fig:sti-read-a-gap. How a ruler gives a guess for period 2, for a group that does not exist."""

from _p1_14 import HOT, PULL

from chb.figlib import FULL, figure
from chb.figlib import physics as ph

HEAVY, RISE, TRUE = 4.4, 1.5, 6.3                        # the guess, the rise for one period, and the true value: invented


@figure("p1-14-how-to-read-a-gap", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="A graph without numbers on its upright axis. Three full points at the periods 3, 4 and 5 lie on a rising line. The "
            "line is drawn on, dashed, to period 2, where a hollow point marks the guess. A full point far above it is the "
            "true value, and an arrow from the guess up to it is the gap.")
def read_a_gap(c):
    f = ph.Frame(c, (1.05, 6.9), (3.4, 9.8))
    f.axes(r"\mathrm{period}", r"t_\mathrm{b}", "", "", xticks=(2, 3, 4, 5), yticks=(), grid=False)
    ys = [HEAVY + RISE * k for k in range(4)]
    c.path([f(2, ys[0]), f(3, ys[1])], color=PULL, width=1.2, dash="dashed")
    c.path([f(3, ys[1]), f(5, ys[3])], color=PULL, width=1.2)
    f.point(2, ys[0], color=PULL, hollow=True)
    for n in (3, 4, 5):
        f.point(n, ys[n - 2], color=PULL)
    f.point(2, TRUE + 1.4, color=HOT)
    c.arrow(f(2, ys[0] + 0.25), f(2, TRUE + 1.15), color=HOT, width=1.4)
    c.text(f(2, 6.3), "3. the gap", pos="left", color=HOT, gap=5)
    c.text(f(2, ys[0]), "2. read the line here: the guess", pos="right", color=PULL, gap=8)
    c.text(f(4, ys[2]), "1. a line through these three", pos="right", color=PULL, gap=8)
    c.text(f(2, TRUE + 1.4), "the true value", pos="right", color=HOT, gap=6)
