"""T4, Chapter 7: a works, two customers and a new order."""

from _t4_07 import arrow, CHLORINE_INK, cross, GREY, page, says, SODA_INK, unit, words, works, WRONG

from chb.figlib import FULL, figure

H = 2.3


@figure("t4-07-check-half-the-chlorine", size=(FULL, H), aspect="auto", kind="drawing",
        alt="A works with one cell hall and two arrows. The first goes to the maker of pipes: the order of 300 tonnes a day is struck out and 150 written below it. The second goes to a paper mill that needs 300 tonnes of soda a day; the amount on the arrow is a question mark.")
def f(c):
    page(c, FULL, H)
    works(c, 0.8, 1.7, 1.25)
    words(c, 1.95, 1.2, "the works")
    arrow(c, [(3.4, 3.3), (5.0, 4.5), (9.0, 4.5)], colour=CHLORINE_INK)
    arrow(c, [(3.4, 2.6), (5.0, 1.6), (9.0, 1.6)], colour=SODA_INK)
    unit(c, 10.9, 4.5, "maker of pipes", w=3.4, h=1.0, colour=CHLORINE_INK)
    unit(c, 10.9, 1.6, ["paper mill", "needs 300 t a day"], w=3.4, h=1.2, colour=SODA_INK)
    words(c, 7.0, 5.35, "chlorine, 300 t a day", colour=CHLORINE_INK)
    c.segment((5.5, 5.35), (8.5, 5.35), color=WRONG, width=0.8)
    words(c, 7.0, 4.85, "new order: 150 t a day", colour=WRONG)
    words(c, 7.0, 1.95, "caustic soda, ? t a day", colour=SODA_INK)
    says(c, 13.3, 0.35, "invented")
