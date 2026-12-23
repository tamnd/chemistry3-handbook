"""S2, Chapter 10, fig:wtr-problem-which-day. Three slices of apple on their lines, with three gaps."""

from _s2 import cards, page
from _s2_10 import line_of, slice_of

from chb.figlib import FULL, figure

COLOURS = "real"


@figure("s2-10-problem-which-day", size=(FULL, 1.9), kind="drawing",
        alt="Three cards with a slice of apple on its line. A: a small gap between the slice and the line. B: a wide gap. C: no gap.")
def problem_which_day(c):
    page(c, FULL, 1.9)
    for a, dry in zip(cards(c, 1.9, "ABC", 3), (0.45, 1.0, 0.0), strict=True):
        q = a.sub((0, 1.12), 1.0)
        line_of(q)
        slice_of(q, dry)
