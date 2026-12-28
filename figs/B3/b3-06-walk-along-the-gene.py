"""B3, Chapter 6, fig:trx-walk. The bubble after 12 and after 22 letters of the gene of insulin: 13 pairs are open each time, and the message has ten letters more. The moving figure is interactive/walk-along-the-gene."""

from _b3 import page
from _b3_01 import words
from _b3_06 import RNA, bubble, first_letters
from chb.figlib import FULL, figure


@figure("b3-06-walk-along-the-gene", size=(FULL, 3.6), aspect="auto", kind="drawing",
        alt="The same piece of a gene twice, with both strands. Above, the open part lies at the letters 1 to 13, and the message has 12 letters. Below, the open part lies ten letters further to the right, the letters behind it are paired again, and the message has 22 letters.")
def walk(c):
    page(c, FULL, 3.6)
    top = first_letters(28)
    for y, n in ((5.75, 12), (1.3, 22)):
        first = max(0, n - 10)
        bubble(c, 1.5, y, top, (first - 2, n), (first, n - 1), 0.41, 0.34, "scriptsize", tail=(0.75, y + 2.75), names=False)
        words(c, 1.7, y + 3.05, f"message, {n} letters", "right", RNA)
    words(c, 12.9, 8.75, "after 12 letters", "left")
    words(c, 12.9, 4.3, "after 22 letters", "left")
