"""B3, Chapter 1, fig:tfp-check-fifth. Two more glasses for the reader. Invented for this page."""

from _b3 import GREY, hook, note, page
from _b3_01 import glass, lines, words
from chb.figlib import FULL, figure


@figure("b3-01-check-a-fifth-glass", size=(FULL, 2.35), aspect="auto", kind="drawing",
        alt="Two glasses. The fifth gets the enzymes for protein and the enzyme for RNA, and a question mark stands beside it. The sixth gets the extract for DNA after it was boiled, and a hook says that the liquid still works.")
def check_a_fifth_glass(c):
    page(c, FULL, 2.35)
    for x, name, rows in ((2.0, "glass 5", ["enzymes for protein", "\\emph{and} the enzyme", "for RNA"]), (8.6, "glass 6", ["the extract for DNA,", "boiled before", "it goes in"])):
        glass(c, x, 0.7, 2.2, 3.3, 0.62)
        lines(c, x + 1.5, 3.4, rows, "right")
        c.path([(x + 2.2, 3.75), (x + 1.5, 4.7), (x + 0.3, 4.7), (x + 0.1, 3.0)], color=GREY, width=1.0, arrow="->", smooth=True)
        words(c, x, 5.5, name)
    words(c, 3.6, 1.6, "Does it work?", "right")
    hook(c, 10.4, 1.6, 0.24)
    words(c, 10.8, 1.6, "still works", "right")
    note(c, 13.4, 0.25)
