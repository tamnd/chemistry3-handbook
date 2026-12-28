"""B3, Chapter 13, fig:sqc-problem-ladder. A ladder with ten rungs for two problems: GCTTAGACCA. Invented."""

from _b3 import note
from _b3_01 import words
from _b3_12 import page
from _b3_13 import ladder
from chb.figlib import FULL, figure


@figure("b3-13-problem-ladder", size=(FULL, 2.8), aspect="auto", kind="drawing",
        alt="A film with the four lanes G, A, T and C and ten stripes. From the bottom to the top they lie in the lanes G, C, T, T, A, G, A, C, C and A.")
def problem_ladder(c):
    page(c, FULL, 2.8)
    ys = ladder(c, 4.5, 0.4, "GCTTAGACCA", 5.4, 1.15)
    words(c, 9.5, ys[0], "bottom", "right", "mutedtext")
    words(c, 9.5, ys[-1], "top", "right", "mutedtext")
    note(c, 13.4, 6.9)
