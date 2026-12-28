"""T3, Chapter 1, fig:www-tested-and-not-tested. Three substances with the quick tests before the sale and the slow question years later."""

from _t3 import GONE, GREY, MASS, arrow, page, tint, words
from chb.figlib import FULL, figure


@figure("t3-01-tested-and-not-tested", size=(FULL, 2.75), kind="drawing",
        alt="A table with three rows. Lead additive: tested, the engine does not knock. Asked years later, the dust in the street "
            "and in the blood. Cooling gas: tested, it does not burn and is no poison. Asked years later, the ozone in the sky. "
            "DDT: tested, it kills insects and not people at once. Asked years later, the fat of animals and the eggs of birds.")
def views(c):
    page(c, FULL, 2.75)
    c.rounded_rect(3.0, 0.3, 7.7, 6.7, 0.15, color=MASS, width=1.0, fill=tint(MASS, 0.92))
    c.rounded_rect(8.35, 0.3, 13.2, 6.7, 0.15, color=GONE, width=1.0, fill=tint(GONE, 0.92))
    words(c, 5.35, 6.25, "tested before the sale", colour=MASS)
    words(c, 10.78, 6.25, "asked years later", colour=GONE)
    rows = [("lead additive", ["the engine", "does not knock"], ["dust in the street,", "lead in the blood"]), ("cooling gas", ["does not burn,", "is no poison"], ["the ozone", "in the sky"]),
            ("DDT", ["kills insects,", "harms nobody at once"], ["the fat of animals,", "the eggs of birds"])]
    for i, (name, before, after) in enumerate(rows):
        y = 4.95 - 1.75 * i
        words(c, 0.3, y, name, pos="right")
        words(c, 5.35, y, before)
        words(c, 10.78, y, after)
        arrow(c, [(7.45, y), (8.6, y)], colour="ink")
        if i < 2:
            c.segment((0.3, y - 0.88), (13.0, y - 0.88), color=GREY, width=0.6, dash="dotted")
