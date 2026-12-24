"""P6, Chapter 2, fig:bol-check-count-five. Empty ladders for the reader: four, although only two are needed."""

from _p6_02 import FULL, GREY, MANY, crowds, levels, page, words

from chb.figlib import figure


@figure("p6-02-check-count-five", size=(FULL, 2.0), kind="drawing",
        alt="Four empty ladders with levels at 0, 1 and 3. Under each is a line for the number of ways.")
def f(c):
    page(c, FULL, 2.0)
    assert len(crowds(5, 5)) == 2 and sum(w for _, w in crowds(5, 5)) == 31
    for i in range(4):
        x = 0.65 + 3.35 * i
        levels(c, x, x + 2.2, 1.35, 1.05, (0, 1, 3), (0, 0, 0), names=True)
        words(c, x - 0.15, 0.45, "ways:", pos="right", color=MANY)
        c.segment((x + 1.0, 0.3), (x + 2.2, 0.3), width=0.6, color=GREY)
