"""T3, Chapter 9, fig:dlt-look-here. The three marks of the chapter: a gate, a card that asks, and the four fields of a test."""

from _t3 import page, words
from _t3_09 import alert_card, bead, four_fields, wall_with_gates
from chb.figlib import FULL, figure


@figure("t3-09-look-here-first", size=(FULL, 2.2), kind="drawing",
        alt="Three marks side by side. Left, a short wall with one gap and a single dot passing through it. Middle, a card with a "
            "plain ring drawn on it and the word ask below. Right, a two-by-two table: the columns are truth, harmful or not, the "
            "rows are the answer, said harmful or said not; two cells carry a tick and two carry a cross.")
def look(c):
    page(c, FULL, 2.2)
    # left: a gate a molecule fits
    wall_with_gates(c, 1.7, 4.6, 1.0, [2.8], width=0.3, gap=0.6)
    bead(c, 1.0, 2.8)
    bead(c, 2.4, 2.8)
    words(c, 1.7, 0.5, "a gate")
    # middle: a card that asks
    alert_card(c, 5.6, 2.9, "ring", w=1.7, h=2.1)
    words(c, 5.6, 0.5, "a question")
    # right: the four fields
    four_fields(c, 9.3, 1.4, ("harmful", "not", "said harmful", "said not"),
                counts=(0, 0, 0, 0), cell=1.1)
    words(c, 10.4, 0.5, "two kinds of mistake")
