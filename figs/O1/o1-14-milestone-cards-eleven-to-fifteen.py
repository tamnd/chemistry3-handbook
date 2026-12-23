"""O1, Chapter 14, fig:map-cards-eleven-to-fifteen. Cards 11 to 15 of the milestone: a molecule, a partner, and an empty place."""

from _o1_14 import cards, page

from chb.figlib import FULL, figure

H = 3.55
ROWS = [
    (["buta-1-3-diene"], "hydrogen bromide,", "once cold, once warm"),
    (["2-methylpropane"], "bromine in light", ""),
    (["propene"], "hydrogen bromide, once", "with a radical to start"),
    ([("2-methylpropan-2-ol", 0.68)], "hydrogen chloride", ""),
    ([("phenol", 0.6), "ethanol"], "hydroxide, with each", "of the two"),
]


@figure("o1-14-milestone-cards-eleven-to-fifteen", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five cards, each with a molecule, a partner, an arrow and a question mark. 11: buta-1,3-diene and "
            "hydrogen bromide, once cold and once warm. 12: 2-methylpropane and bromine in light. 13: propene and "
            "hydrogen bromide, once with a radical to start and once without. 14: 2-methylpropan-2-ol and hydrogen "
            "chloride. 15: phenol and ethanol, each with hydroxide.")
def cards_eleven_to_fifteen(c):
    page(c, FULL, H)
    cards(c, 11, ROWS)
