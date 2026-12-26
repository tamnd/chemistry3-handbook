"""M1, Chapter 4, fig:stg-answer-crowd-at-80. The crowd of the problem, sorted by length."""

from _m1_04 import ONE, crowd, page, squares, words

from chb.figlib import FULL, figure

SEED, STEP, X = 118, 0.62, 1.6


@figure("m1-04-answer-crowd-at-80", size=(FULL, 2.2), kind="particles",
        alt="Eight rows of squares under each other: 13, 11, 8, 3, 2, 1, 1 and 1 units. A dashed line stands at 5 units, the mean.")
def answer(c):
    page(c, FULL, 2.2)
    chains = crowd(40, 32, SEED)
    assert sum(chains) == 40 and len(chains) == 8
    for k, n in enumerate(chains):
        y = 5.2 - 0.55 * k
        words(c, X - 0.3, y, str(n), pos="left")
        squares(c, X, y, n, step=STEP, single=ONE)
    c.segment((X + 5 * STEP, 0.75), (X + 5 * STEP, 5.45), color="ink", width=1.1, dash="dashed")
    words(c, X + 5 * STEP, 0.35, "mean 5")
