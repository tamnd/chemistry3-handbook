"""A2, Chapter 6, fig:cnm-look-here. A hundred nuclei of carbon atoms as dots, and one of them is drawn dark: 13C is 1.07 % of natural carbon."""

from _a2 import CARBON, GREY, page, tint
from _a2_06 import words

from chb.figlib import FULL, figure

H = 1.65
ONE = (13, 1)           # column and row of the dot that answers


@figure("a2-06-look-here-first", size=(FULL, H), aspect="auto", kind="particles",
        alt="A hundred dots in five rows of twenty. Ninety-nine are pale and one, in the fourteenth column, is dark. The words say: silent, 99, and answers, 1.")
def look_here(c):
    page(c, FULL, H)
    for i in range(20):
        for j in range(5):
            x, y = 0.78 + 0.626 * i, 3.75 - 0.6 * j
            one = (i, j) == ONE
            c.circle((x, y), 0.21, color=CARBON if one else GREY, fill=CARBON if one else tint(GREY, 0.85), width=0.6)
    words(c, 0.55, 0.5, "$^{12}$C: silent, about 99 of 100", "mutedtext", pos="right", gap=0)
    words(c, 12.9, 0.5, "$^{13}$C: answers, about 1 of 100", CARBON, pos="left", gap=0)
