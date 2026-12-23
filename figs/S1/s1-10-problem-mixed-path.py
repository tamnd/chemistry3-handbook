"""S1, Chapter 10, fig:frm-problem-mixed-path. Problem: the way of a jumper in the wrong order."""

from _s1 import page
from _s1_10 import cards, fleece, jumper, sheep, yarn

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s1-10-problem-mixed-path", size=(FULL, 2.1), kind="drawing",
        alt="Four cards with letters. A: a red ball of yarn. B: a sheep. C: a red jumper. D: a heap of loose white wool.")
def problem_mixed_path(c):
    page(c, FULL, 2.1)
    a, b, d, e = cards(c, 2.1, ("A", "B", "C", "D"))
    yarn(a, 0.95)
    sheep(b.sub((-0.1, 0.05), 0.82))
    jumper(d)
    fleece(e.sub((0, 0.1)), 1.15)
