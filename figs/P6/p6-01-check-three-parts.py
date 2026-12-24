"""P6, Chapter 1, fig:thr-check-three-parts. The question: a gas in the first of three equal parts."""

from _p6_01 import FULL, GREY, atoms, bead, box, page, words

from chb.figlib import figure


@figure("p6-01-check-three-parts", size=(FULL, 1.5), kind="drawing",
        alt="A long box with two walls that divide it into three equal parts. Sixteen atoms are in the first part, "
            "and the second and the third part are empty.")
def f(c):
    page(c, FULL, 1.5)
    box(c, 0.9, 1.1, 12.3, 3.1)
    for k in (1, 2):
        c.segment((0.9 + 3.8 * k, 1.1), (0.9 + 3.8 * k, 3.1), width=2.2)
    for q in atoms(8, 16, 0.9, 1.1, 4.7, 3.1, r=0.12):
        bead(c, *q, r=0.12)
    for k, s in enumerate(("gas", "empty", "empty")):
        words(c, 2.8 + 3.8 * k, 0.6, s, color=GREY)
    for k in (1, 2):
        words(c, 0.9 + 3.8 * k, 3.45, ("first wall", "second wall")[k - 1])
