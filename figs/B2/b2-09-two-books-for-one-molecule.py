"""B2, Chapter 9: two books for one molecule."""

from _b2_09 import BOOKS, METAL, NITROGEN, amino, ball, carbon, page, tray, words
from chb.figlib import FULL, figure


@figure("b2-09-two-books-for-one-molecule", size=(FULL, 2.5), aspect="auto", kind="drawing",
        alt="Alanine on the left. An upper road takes its three carbon atoms to pyruvate and to three carbon dioxide molecules, and "
            "loaded trays leave. A lower road takes its nitrogen atom to glutamate and into urea.")
def two_books_for_one_molecule(c):
    page(c, FULL, 2.5)
    amino(c, (1.0, 2.9), "alanine", bond=0.66)
    words(c, 1.6, 1.75, "alanine")
    c.arrow((3.0, 3.6), (4.1, 4.6), color=BOOKS["carbon"], width=1.4)
    c.arrow((3.0, 2.9), (4.1, 1.7), color=NITROGEN, width=1.8)
    words(c, 4.3, 5.75, "the book of the carbon", BOOKS["carbon"], "right")
    words(c, 4.3, 2.55, "the book of the nitrogen", NITROGEN, "right")
    for k in range(3):
        carbon(c, 4.6 + 0.42 * k, 4.75)
        carbon(c, 9.6 + 1.1 * k, 4.75)
        words(c, 9.6 + 1.1 * k, 4.3, r"$\mathrm{CO_2}$")
    words(c, 5.0, 4.3, "pyruvate")
    c.arrow((6.0, 4.75), (9.1, 4.75), color=BOOKS["carbon"], width=1.4)
    for k in range(4):
        tray(c, 6.55 + 0.6 * k, 5.2, True, k == 3, 0.2, "")
    words(c, 7.5, 4.3, "electrons leave")
    ball(c, 4.9, 1.5)
    words(c, 4.9, 0.95, "on glutamate")
    c.arrow((6.0, 1.5), (9.1, 1.5), color=NITROGEN, width=1.8)
    words(c, 7.5, 0.95, "only carried")
    ball(c, 10.2, 1.5)
    words(c, 10.7, 1.5, "C")
    ball(c, 11.2, 1.5, colour=METAL)
    words(c, 10.7, 0.95, "in urea")
