"""B3, Chapter 6, fig:trx-bubble. Letters 5 to 31 of the gene of insulin with both strands, 13 open pairs, and a message of 20 letters of which the last ten are paired with the strand that is read (as many as the entry 6ALH has)."""

from _b3 import page
from _b3_01 import words
from _b3_06 import MACHINE, RNA, bubble, first_letters
from chb.figlib import FULL, figure


@figure("b3-06-bubble", size=(FULL, 2.55), aspect="auto", kind="drawing",
        alt="Two strands of DNA with letters. The upper, printed strand runs from 5 prime at the left to 3 prime at the right, the lower, read strand the other way. In the middle 13 pairs are open. Ten letters of a message are paired with the read strand, their 3 prime end points to the right, and the older part of the message leaves at the upper left with its 5 prime end.")
def draw(c):
    page(c, FULL, 2.55)
    bubble(c, 1.0, 1.85, first_letters(31)[4:], (4, 16), (6, 15), tail=(1.6, 5.35))
    words(c, 1.9, 5.7, "message", "right", RNA)
    words(c, 6.7, 5.35, "RNA polymerase", "right", MACHINE)
    c.arrow((10.6, 5.35), (12.6, 5.35), color=MACHINE, width=1.8)
