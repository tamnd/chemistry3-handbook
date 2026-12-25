"""B3, Chapter 1, fig:tfp-check-new-phages. Two glasses: labelled coats on the left, labelled threads on the right. Which new phages carry a label?"""

from _b3 import GREY, PHOSPHORUS, SULFUR, page
from _b3_01 import cell, panel, phage, star, words
from chb.figlib import FULL, figure


@figure("b3-01-check-new-phages", size=(FULL, 2.7), aspect="auto", kind="drawing",
        alt="Two panels. In each a phage sits on a cell, an arrow leads to a group of new phages, and a question mark stands beside them. On the left stars mark the coat of the parent, on the right stars mark its thread.")
def check_new_phages(c):
    page(c, FULL, 2.7)
    for x, title, ink, coat in ((0.1, "coats with a label", SULFUR, True), (6.9, "threads with a label", PHOSPHORUS, False)):
        panel(c, x, 0.15, x + 6.45, 6.7, ink, 0.96)
        words(c, x + 3.5, 6.25, title)
        star(c, x + 1.55, 6.25, ink, 0.16)
        cell(c, x + 1.55, 1.7, 2.5, 1.7)
        phage(c, x + 1.55, 2.56, 1.45, coat=coat, thread=not coat)
        words(c, x + 1.55, 0.5, "a parent")
        c.arrow((x + 2.95, 2.6), (x + 3.65, 2.6), color=GREY, width=1.2)
        for a, b in ((4.3, 3.7), (5.2, 3.9), (6.05, 3.7), (4.3, 2.35), (5.2, 2.55), (6.05, 2.35), (4.75, 1.05), (5.6, 1.05)):
            phage(c, x + a, b, 0.6, small=True)
        words(c, x + 5.15, 0.5, "new phages: a label?")
