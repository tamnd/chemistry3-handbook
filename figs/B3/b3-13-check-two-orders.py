"""B3, Chapter 13, fig:sqc-check-orders. Two texts with a repeat: A R B R C and A R B R C R D."""

from _b3_01 import words
from _b3_12 import page
from _b3_13 import row
from chb.figlib import FULL, figure


@figure("b3-13-check-two-orders", size=(FULL, 1.4), aspect="auto", kind="story",
        alt="Two bars made of pieces. Text 1 is A, R, B, R, C. Text 2 is A, R, B, R, C, R, D. The pieces R are grey and have the same length. A short dark bar beside them shows the length of a read; it is shorter than R.")
def check_orders(c):
    page(c, FULL, 1.4)
    row(c, 1.6, 2.7, "ARBRC")
    row(c, 1.6, 1.45, "ARBRCRD")
    words(c, 0.1, 2.7, "text 1", "right")
    words(c, 0.1, 1.45, "text 2", "right")
    c.segment((1.6, 0.4), (2.6, 0.4), color="ink", width=2.6)
    words(c, 2.8, 0.4, "a read", "right")
