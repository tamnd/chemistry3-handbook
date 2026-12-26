"""O2, Chapter 13, fig:sug-check-number. Two sugars without numbers: β-mannose turned by half a turn on the paper, and the ring of five of β-fructose."""

from _o2_13 import Flat, page, say

from chb.figlib import FULL, figure

H = 1.85


@figure("o2-13-check-number-the-ring", size=(FULL, H), aspect="auto", kind="structure",
        alt="Two flat rings without numbers. The first has six corners and stands on its head: the oxygen atom of the ring is below at the left, and a CH2OH hangs down at the right. The second has five corners. At its right corner it has both an OH and a CH2OH, and at its left corner a CH2OH.")
def check(c):
    page(c, FULL, H)
    Flat(c, 3.7, 2.6, "man", "b", 1.1, paper=True, mark=False)
    Flat(c, 9.6, 2.5, "frf", "b", 1.15, mark=False)
    say(c, 3.7, 0.45, "first sugar")
    say(c, 9.6, 0.45, "second sugar")
