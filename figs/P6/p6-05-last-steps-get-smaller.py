"""P6, Chapter 5, fig:stp-shrinking. The rungs of the chlorine bond: equal steps, and the levels from the spectrum."""

from _p6_05 import ENERGY, FULL, GREY, SMALL, STORE, page, words
from _p6_numbers import CONSTANTS

from chb.figlib import figure


@figure("p6-05-last-steps-get-smaller", size=(FULL, 3.4), kind="energy-profile",
        alt="Two ladders side by side from rung 0 to rung 10. Left the steps are equal. Right each step is a little smaller than "
            "the one before. Thin lines join equal rungs; they are level at the foot and slope down at the top, where the true "
            "level is 0.43 of a step lower.")
def f(c):
    page(c, FULL, 3.4)
    we, wexe = CONSTANTS["Cl2"][:2]
    step = we - 2 * wexe
    y0, k = 0.65, 0.665
    words(c, 3.2, 8.1, "equal steps", color=STORE)
    words(c, 9.9, 8.1, "from the spectrum", color=ENERGY)
    for v in range(11):
        true = v - wexe * v * (v - 1) / step
        a, b = y0 + k * v, y0 + k * true
        c.segment((1.5, a), (5.0, a), width=1.4, color=STORE)
        c.segment((8.1, b), (11.6, b), width=1.4, color=ENERGY)
        c.segment((5.0, a), (8.1, b), width=0.5, color=GREY)
        words(c, 1.2, a, str(v), pos="left", size=SMALL)
    c.segment((8.1, a), (11.6, a), width=0.7, color=GREY, dash="dashed")
    assert round(10 - true, 2) == 0.43
    words(c, 11.75, (a + b) / 2, "0.43 step", pos="right", size=SMALL, color=ENERGY)
    words(c, 11.75, y0, "rung 0", pos="right", size=SMALL, color=GREY)
