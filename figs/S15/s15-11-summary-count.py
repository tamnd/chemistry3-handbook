"""S15, Chapter 11, fig:bur-summary-count. Bread counted with cheese above, and H+ counted with OH- below."""

from _s15 import page
from _s15_11 import MARK, bread, cheese, ion, over, words

from chb.figlib import FULL, figure


@figure("s15-11-summary-count", size=(FULL, 2.6), kind="drawing",
        alt="Two pairs of rows. Above, four slices of bread have a slice of cheese each, and a fifth slice of cheese is left over in a dashed frame. Below, four H+ have an OH- each, and a fifth OH- is left over in a dashed frame.")
def f(c):
    page(c, FULL, 2.6)
    words(c, 0.2, 5.75, "what you do not know", pos="right", gap=0)
    words(c, 0.2, 4.55, "what you count with", pos="right", gap=0)
    words(c, 0.2, 2.35, "what you do not know", pos="right", gap=0)
    words(c, 0.2, 1.1, "what you count with", pos="right", gap=0)
    for i in range(5):
        x = 5.6 + 1.5 * i
        if i < 4:
            c.segment((x, 4.9), (x, 5.3), color=MARK, width=1.0)
            c.segment((x, 1.4), (x, 2.1), color=MARK, width=1.0)
            bread(c, x, 5.75, 0.9)
            ion(c, x, 2.35, "H+", 0.36)
        cheese(c, x, 4.5, 0.9)
        ion(c, x, 1.1, "OH-", 0.33)
    over(c, 11.6, 4.5, 1.25, 1.1)
    over(c, 11.66, 1.13, 1.35, 1.1)
    words(c, 12.35, 5.4, "left over", color=MARK)
    words(c, 12.35, 2.05, "left over", color=MARK)
    c.segment((0.2, 3.4), (13.2, 3.4), color="light", width=0.8)
