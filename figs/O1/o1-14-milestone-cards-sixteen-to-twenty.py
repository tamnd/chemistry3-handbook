"""O1, Chapter 14, fig:map-cards-sixteen-to-twenty. Cards 16 to 20 of the milestone: a molecule, a partner, and an empty place."""

from _o1_14 import cards, page

from chb.figlib import FULL, figure

H = 3.55
ROWS = [
    (["2-2-dimethyloxirane"], "methanol and an acid,", "or methanol and methoxide"),
    ([("1-bromo-4-tert-butylcyclohexane-cis", 0.47), ("1-bromo-4-tert-butylcyclohexane-trans", 0.47)], "a strong base:", "which one is faster?"),
    ([("butan-1-ol", 0.47), ("butan-2-ol", 0.47), ("2-methylpropan-2-ol", 0.47)], "an oxidant, with each", "of the three"),
    ([("2-2-5-7-8-pentamethylchroman-6-ol", 0.38)], "a peroxyl radical,", "in oil"),
    (["4-bromobutan-1-ol"], "a base", ""),
]


@figure("o1-14-milestone-cards-sixteen-to-twenty", size=(FULL, H), aspect="auto", kind="drawing",
        alt="Five cards, each with a molecule, a partner, an arrow and a question mark. 16: 2,2-dimethyloxirane with "
            "methanol, once with an acid and once with methoxide. 17: cis- and trans-1-bromo-4-tert-butylcyclohexane "
            "with a strong base; which is faster? 18: butan-1-ol, butan-2-ol and 2-methylpropan-2-ol, each with an "
            "oxidant. 19: the head of vitamin E and a peroxyl radical in oil. 20: 4-bromobutan-1-ol and a base.")
def cards_sixteen_to_twenty(c):
    page(c, FULL, H)
    cards(c, 16, ROWS)
