"""O1, Chapter 14, fig:map-cards-six-to-ten. Cards 6 to 10 of the milestone: a molecule, a partner, and an empty place."""

from _o1_14 import cards, page

from chb.figlib import FULL, figure

H = 3.55
ROWS = [
    (["but-1-yne"], "a strong base,", "then bromoethane"),
    ([("1-methylcyclohexene", 0.62)], "hydrogen bromide", ""),
    ([("cyclohexene", 0.62)], "bromine", ""),
    (["2e-but-2-ene", "2z-but-2-ene"], "bromine, with each", "of the two"),
    ([("1-methylcyclohexene", 0.62)], "borane,", "then a peroxide"),
]


@figure("o1-14-milestone-cards-six-to-ten", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five cards, each with a molecule, a partner, an arrow and a question mark. 6: but-1-yne with a strong "
            "base and then bromoethane. 7: 1-methylcyclohexene and hydrogen bromide. 8: cyclohexene and bromine. 9: "
            "the two but-2-enes, each with bromine. 10: 1-methylcyclohexene with borane and then a peroxide.")
def cards_six_to_ten(c):
    page(c, FULL, H)
    cards(c, 6, ROWS)
