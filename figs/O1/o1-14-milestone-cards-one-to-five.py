"""O1, Chapter 14, fig:map-cards-one-to-five. Cards 1 to 5 of the milestone: a molecule, a partner, and an empty place."""

from _o1_14 import cards, page

from chb.figlib import FULL, figure

H = 3.55
ROWS = [
    (["3-methylbut-1-ene"], "hydrogen chloride", ""),
    (["2-bromobutane-r"], ("ethanethiolate",), ""),
    (["2-bromo-2-methylpropane"], "water", ""),
    (["2-bromo-2-methylbutane"], ("ethoxide",), ""),
    (["1-bromo-2-2-dimethylpropane"], ("ethoxide",), ""),
]


@figure("o1-14-milestone-cards-one-to-five", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five cards, each with a molecule, a partner, an arrow and a question mark. 1: 3-methylbut-1-ene and "
            "hydrogen chloride. 2: (R)-2-bromobutane and the ethanethiolate ion. 3: 2-bromo-2-methylpropane and "
            "water. 4: 2-bromo-2-methylbutane and the ethoxide ion. 5: 1-bromo-2,2-dimethylpropane and the ethoxide "
            "ion.")
def cards_one_to_five(c):
    page(c, FULL, H)
    cards(c, 1, ROWS)
