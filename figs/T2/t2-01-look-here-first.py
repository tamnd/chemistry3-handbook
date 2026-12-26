"""T2, Chapter 1, fig:stw-look-here-first. One walker with a fair coin, and two arrows of the same length."""

from _t2 import GREY, MOLECULES, STILL, words
from _t2_01 import coin, page, person

from chb.figlib import FULL, figure


@figure("t2-01-look-here-first", size=(FULL, 2.0), kind="drawing",
        alt="A walker stands on a line with a coin over his head. An arrow of the same length goes to the left for tails and to the "
            "right for heads. Each has the chance one half.")
def views(c):
    page(c, FULL, 2.0)
    m = 6.73
    c.segment((1.2, 1.1), (12.2, 1.1), color=GREY, width=1.0)
    for k in range(-2, 3):
        c.segment((m + 2.4 * k, 0.98), (m + 2.4 * k, 1.22), color=GREY, width=1.0)
    person(c, m, 1.1, 1.75)
    coin(c, m, 3.75, "?", r=0.45)
    for s, side, name in ((-1, "tails", "one step to the left"), (1, "heads", "one step to the right")):
        c.arrow((m + 0.5 * s, 1.75), (m + 2.4 * s, 1.75), color=MOLECULES, width=2.2)
        coin(c, m + 3.0 * s, 3.05, side[0].upper(), colour=STILL)
        words(c, m + 3.0 * s, 2.3, [side + ": " + "chance ½"])
        words(c, m + 3.5 * s, 0.55, name, colour=MOLECULES)
