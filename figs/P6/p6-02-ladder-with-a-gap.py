"""P6, Chapter 2, fig:bol-ladder-with-a-gap. Two ladders side by side, with the steps that a molecule can take."""

from _p6_02 import ENERGY, FULL, GREY, SMALL, arrow, levels, page, words

from chb.figlib import figure


@figure("p6-02-ladder-with-a-gap", size=(FULL, 2.5), kind="drawing",
        alt="On the left levels at 0, 1, 2 and 3 with steps of one unit. On the right levels at 0, 1 and 3 only. "
            "An arrow of one unit goes from 0 to 1, an arrow of two units goes from 1 to 3. The place at 2 is "
            "empty.")
def f(c):
    page(c, FULL, 2.5)
    for x, es, s in ((2.0, (0, 1, 2, 3), "equal steps"), (8.3, (0, 1, 3), "a ladder with a gap")):
        levels(c, x, x + 2.6, 1.3, 1.4, es, [0] * len(es), names=True)
        words(c, x + 1.3, 0.5, s)
    arrow(c, (1.05, 1.2), (1.05, 5.8), color=GREY)
    words(c, 1.05, 6.0, "energy", color=ENERGY)
    for x, a, b, s in ((3.3, 0, 1, "1 unit"), (3.3, 1, 2, "1 unit"), (3.3, 2, 3, "1 unit"), (9.6, 0, 1, "1 unit"), (9.6, 1, 3, "2 units")):
        arrow(c, (x, 1.3 + 1.4 * a + 0.06), (x, 1.3 + 1.4 * b - 0.04), color=ENERGY, width=1.4)
        words(c, x + 0.12, 1.3 + 0.7 * (a + b), s, pos="right", color=ENERGY, size=SMALL)
