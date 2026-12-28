"""T3, Chapter 8, fig:dgr-error-biodegradable-anywhere. How long one kind of bag was still there in the sea and in the soil."""

from _t3 import WATER, arrow, page, says, words
from _t3_03 import bar, Paper
from _t3_08 import MUD

from chb.figlib import FULL, figure


@figure("t3-08-error-biodegradable-anywhere", size=(FULL, 2.9), kind="graph",
        alt="Two bars on a scale of months from 0 to 36. The bar for the sea ends before 3 months. The bar for the soil goes to 27 "
            "months and has an open end with an arrow.")
def views(c):
    page(c, FULL, 2.9)
    f = Paper(c, (3.0, 12.6), (1.65, 6.6), (0, 36), (0, 2))
    f.bottom([0, 6, 12, 18, 24, 30, 36], "months")
    a, b = f.at(3, 0)[0], f.at(27, 0)[0]
    bar(c, 3.0, 4.75, a - 3.0, 0.95, WATER)
    words(c, a + 0.25, 5.22, "gone within 3 months", pos="right", colour=WATER)
    words(c, 2.75, 5.22, "in the sea", pos="left")
    bar(c, 3.0, 2.45, b - 3.0, 0.95, MUD)
    arrow(c, [(b + 0.1, 2.92), (b + 1.3, 2.92)], colour=MUD, width=2)
    words(c, 2.75, 2.92, "in the soil", pos="left")
    words(c, b, 3.85, "still there after 27 months", pos="left", colour=MUD)
    says(c, 13.1, 6.95, "measured on bags with the word compostable")
