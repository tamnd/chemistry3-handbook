"""F1, Chapter 9, fig:eig-order-counts. The same two steps in both orders, from the same flask, end at two mixtures."""

import numpy as np

from _f1_09 import FIRST, KEEP, SECOND, TAKE, M

from chb.figlib import FULL, figure

START = np.array([100.0, 0.0])
ONE, TWO = M @ START, TAKE @ M @ START
THREE = M @ TAKE @ START
assert np.allclose(ONE, (80, 20)) and np.allclose(TWO, (80, 10)) and np.allclose(TAKE @ START, START) and np.allclose(THREE, (80, 20))


@figure("f1-09-order-counts", size=(FULL, 2.5), panels=2, kind="drawing",
        alt="Two graphs with alpha to the right and beta up. Left: from 100, 0 the wait leads to 80, 20 and then the enzyme leads down "
            "to 80, 10. Right: from 100, 0 the enzyme changes nothing, and the wait leads to 80, 20.")
def order_counts(left, right):
    u = 0.082

    def at(p):
        return np.array([(p[0] - 60) * u, p[1] * u])
    for c in (left, right):
        c.fixed = 1.0
        c.grid(0, 50 * u, 0, 30 * u, step=10 * u, color="light")
        c.text(at((110, 0)), "α", pos="right", gap=4)
        c.text(at((60, 30)), "β", pos="above", gap=3)
        for v in (60, 80, 100):
            c.text(at((v, 0)), str(v), pos="below", gap=4, tick=True)
        for v in (10, 20):
            c.text(at((60, v)), str(v), pos="left", gap=4, tick=True)
        c.point(at(START), r=2.6)
        c.text(at(START), "start", pos="above right", gap=4)
        c.arrow(at(START), at(ONE), color=FIRST, width=2.0)
        c.text(at((90, 10)), "wait", pos="above right", gap=4, color=FIRST)
        c.view(-0.55, 4.7, -0.55, 2.8)
    left.arrow(at(ONE), at(TWO), color=SECOND, width=2.0)
    left.text(at((80, 15)), "take", pos="left", gap=4, color=SECOND)
    left.point(at(TWO), color=KEEP, r=2.8)
    left.text(at(TWO), "(80, 10)", pos="below", gap=6, color=KEEP)
    right.point(at(THREE), color=KEEP, r=2.8)
    right.text(at(THREE), "(80, 20)", pos="above", gap=6, color=KEEP)
    right.text(at((97, 3)), "take: no β yet", pos="left", gap=8, color=SECOND)
    left.caption = "wait, then take"
    right.caption = "take, then wait"
