"""I2, Chapter 7, fig:hmp-answer-holes. The three ions named, with the reasons."""

from _i2_07 import page, table
from chb.figlib import FULL, figure


@figure("i2-07-answer-three-holes", size=(FULL, 2.2), aspect="auto", kind="drawing",
        alt="A table. A is chromium(III) with three d electrons, one in each low place, nothing to gain by a stretch. B is manganese(III) with four, one on the upper shelf, two neighbours go away. C is copper(II) with nine, in the hole with four, and the hole "
            "is pressed flat.")
def answer_three_holes(c):
    page(c, FULL, 2.2)
    rows = (("A", "chromium(III)", "3", "one in each low place", "six equal"), ("B", "manganese(III)", "4", "one alone on the upper shelf", "two go away"), ("C", "copper(II)", "9", "one place short, among three", "pressed flat"))
    table(c, (0.2, 1.0, 5.0, 5.8, 11.0), 4.9, ("", "ion", "d", "electrons", "the hole"), rows, step=1.25, left=(0, 1, 3, 4), bold=(0, 1))
