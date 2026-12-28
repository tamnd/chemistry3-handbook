"""B3, Chapter 13, fig:sqc-check-ladder. A ladder to read: TCAGGATNCTAA, where N has no stripe. Invented."""

from _b3 import note
from _b3_01 import words
from _b3_12 import page
from _b3_13 import ladder
from chb.figlib import FULL, figure

TEXT = "TCAGGATNCTAA"


@figure("b3-13-check-read-the-ladder", size=(FULL, 3.0), aspect="auto", kind="drawing",
        alt="A film with the four lanes G, A, T and C. From the bottom to the top the stripes lie in the lanes T, C, A, G, G, A, T. Then one height has no stripe in any lane, and a question mark stands beside it. After it come C, T, A and A.")
def check_ladder(c):
    page(c, FULL, 3.0)
    ys = ladder(c, 4.5, 0.4, TEXT, 5.9, 1.15)
    words(c, 9.4, ys[TEXT.index("N")], "?", "right")
    c.arrow((3.9, ys[0]), (3.9, ys[-1]), color="ink", width=1.2)
    words(c, 3.75, ys[0], "shortest", "left", "mutedtext")
    words(c, 3.75, ys[-1], "longest", "left", "mutedtext")
    note(c, 13.4, 0.45)
