"""O1, Chapter 12, fig:rad-check-hbr. A check question: which product under which start?"""

from _o1_12 import page, put, skeletal, words

from chb.figlib import FULL, figure

H = 1.75
FOUR = [("2-methylpropene", 1.7, "HBr", "no radicals"), ("2-methylpropene", 5.05, "HBr", "a peroxide"), ("2e-but-2-ene", 8.4, "HBr", "a peroxide"),
        ("propene", 11.75, "HCl", "a peroxide")]


@figure("o1-12-check-which-hbr", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Four cases. A: 2-methylpropene and HBr, no radicals. B: 2-methylpropene and HBr with a peroxide. C: but-2-ene and HBr with a "
            "peroxide. D: propene and HCl with a peroxide.")
def check_which_hbr(c):
    page(c, FULL, H)
    for (name, x, acid, start), letter in zip(FOUR, "ABCD"):
        put(c, lambda cc, p: skeletal(cc, name, p, bond=0.85), x - 0.8, 3.3)
        words(c, x, 1.75, "with $\\mathrm{%s}$" % acid)
        words(c, x, 1.25, start, "mutedtext")
        words(c, x, 0.4, letter, "accent")
