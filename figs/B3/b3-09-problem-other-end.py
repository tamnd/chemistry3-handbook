"""B3, Chapter 9, fig:rbs-problem-other-end. A short invented message that somebody drew with its 3' end at the left, for a problem."""

from _b3 import page
from _b3_01 import words
from _b3_09 import message
from chb.figlib import FULL, figure


@figure("b3-09-problem-other-end", size=(FULL, 0.95), aspect="auto", kind="drawing",
        alt="A message of twelve letters. At its left end stands 3 prime and at its right end 5 prime. From left to right the letters are G A U C C G G U C G U A.")
def other_end(c):
    page(c, FULL, 0.95)
    at = message(c, 4.8, 1.2, "GAUCCGGUCGUA", 0, frames=False)
    words(c, at[0] - 0.45, 1.2, "3\u2032", "left")
    words(c, at[-1] + 0.45, 1.2, "5\u2032", "right")
