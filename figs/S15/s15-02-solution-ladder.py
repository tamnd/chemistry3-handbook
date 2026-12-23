"""S15, Chapter 2, fig:doz-solution-ladder. The ladder of powers of ten with the four amounts."""

from _s15_02_ladder import ladder

from chb.figlib import FULL, figure


@figure("s15-02-solution-ladder", size=(FULL, 1.75), kind="graph",
        alt="A line of powers of ten from 1 to ten to the 25. D, the dozen, stands at 12. C stands at 3.0 times ten to the 18, B at 1.2 times ten to the 21 and A at 1.8 times ten to the 24.")
def filled(c):
    ladder(c, 1.75, filled=True)
