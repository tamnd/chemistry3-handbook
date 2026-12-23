"""S15, Chapter 2, fig:doz-problem-ladder. The ladder of powers of ten."""

from _s15_02_ladder import ladder

from chb.figlib import FULL, figure


@figure("s15-02-problem-ladder", size=(FULL, 0.9), kind="graph",
        alt="An empty line of powers of ten from 1 to ten to the 25, with a mark for each step and a number at every fifth mark.")
def empty(c):
    ladder(c, 0.9, filled=False)
