"""T4, Chapter 8: two bags with their labels"""

from _t4_08 import bag, chem, GREY, GYPSUM_INK, page, PHOSPHATE_INK, says, words

from chb.figlib import FULL, figure

H = 2.4


@figure("t4-08-check-which-has-gypsum", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Two bags of 50 kg. The left one says 0-20-0, and sulfur 12. The right one says 0-45-0, and sulfur 0. Below, what the four numbers stand for: nitrogen, P2O5, K2O, sulfur.")
def f(c):
    page(c, FULL, H)
    for x, title, lines in ((3.6, "50 kg", ("0-20-0", "sulfur 12")), (9.0, "50 kg", ("0-45-0", "sulfur 0"))):
        bag(c, x, 1.75, 3.2, 3.6, (), GREY)
        words(c, x, 4.75, title)
        words(c, x, 3.75, r"\Large " + lines[0])
        words(c, x, 2.7, lines[1])
    words(c, 6.3, 3.6, "or")
    words(c, 6.7, 1.1, r"in percent: nitrogen as N, phosphorus as $\mathrm{P_2O_5}$, potassium as $\mathrm{K_2O}$, sulfur as S", colour=GREY)
    says(c, 13.3, 0.4, "invented")
