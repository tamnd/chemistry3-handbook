"""F7, Chapter 1, fig:kal-letters. Five capital letters as flat shapes with equal strokes."""

from _f7 import page
from _f7_01 import letter

from chb.figlib import WIDE, figure


@figure("f7-01-check-count-the-letters", size=(WIDE, 1.0), kind="drawing",
        alt="Five capital letters with equal strokes: A, N, H, O and F. The O is longer than it is wide.")
def letters(c):
    page(c, WIDE, 1.0)
    for k, name in enumerate("ANHOF"):
        letter(c, name, (1.2 + 2.1 * k, 1.27), 1.7, width=5.5)
